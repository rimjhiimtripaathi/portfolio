from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.database import engine, Base
from app.routers import blog, contact, projects

Base.metadata.create_all(bind=engine)

app = FastAPI(title='Portfolio API', version='0.1.0')

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins.split(','),
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

app.include_router(blog.router)
app.include_router(contact.router)
app.include_router(projects.router)


@app.get('/api/health')
def health():
    return {'status': 'ok'}
