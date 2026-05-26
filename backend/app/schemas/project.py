from pydantic import BaseModel


class RepoResponse(BaseModel):
    id: int
    name: str
    full_name: str
    html_url: str
    description: str | None
    language: str | None
    stargazers_count: int
    forks_count: int
    topics: list[str]
    updated_at: str
