import json
from datetime import datetime, timezone

import httpx
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.config import settings
from app.models.project import CachedRepo

GITHUB_API = 'https://api.github.com'
CACHE_TTL_SECONDS = 300  # 5 minutes


def _fetch_from_github(owner: str) -> list[dict]:
    headers = {'Accept': 'application/vnd.github.v3+json', 'User-Agent': 'portfolio-app'}
    if settings.github_token:
        headers['Authorization'] = f'Bearer {settings.github_token}'

    url = f'{GITHUB_API}/users/{owner}/repos?sort=updated&per_page=30&type=owner'
    resp = httpx.get(url, headers=headers, timeout=15)

    if resp.status_code == 403:
        raise ValueError('GitHub API rate limit exceeded. Try again later.')
    if not resp.is_success:
        raise ValueError(f'GitHub API error: {resp.status_code}')

    repos = resp.json()
    return [r for r in repos if not r.get('fork')]


def _serialize_repo(repo: dict) -> dict:
    return {
        'id': repo['id'],
        'name': repo['name'],
        'full_name': repo['full_name'],
        'html_url': repo['html_url'],
        'description': repo.get('description'),
        'language': repo.get('language'),
        'stargazers_count': repo.get('stargazers_count', 0),
        'forks_count': repo.get('forks_count', 0),
        'topics': repo.get('topics', []),
        'updated_at': repo.get('updated_at', ''),
    }


def get_projects(db: Session, owner: str = 'rimjhiimtripaathi') -> list[dict]:
    now = datetime.now(timezone.utc).replace(tzinfo=None)

    cached = db.execute(select(CachedRepo).where(CachedRepo.owner == owner)).scalar_one_or_none()

    if cached and (now - cached.fetched_at).total_seconds() < CACHE_TTL_SECONDS:
        return json.loads(cached.repo_data)

    try:
        raw_repos = _fetch_from_github(owner)
    except ValueError:
        if cached:
            return json.loads(cached.repo_data)
        raise

    serialized = [_serialize_repo(r) for r in raw_repos]

    if cached:
        cached.repo_data = json.dumps(serialized)
        cached.fetched_at = now
    else:
        cached = CachedRepo(owner=owner, repo_data=json.dumps(serialized), fetched_at=now)
        db.add(cached)

    db.commit()
    return serialized
