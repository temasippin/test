import logging
from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api import router as api_router
from core.config import settings
from core.logging.logger import LOGGING
from core.logging.middlewares.logging import LoggingMiddleware
from core.models import Base, db_helper
from core.repositories.superuser import SuperUserRepo


@asynccontextmanager
async def lifespan(app: FastAPI):
    # startup
    async with db_helper.engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # Create superuser if not exists
    async with db_helper.context_session() as session:
        superuser_repo = SuperUserRepo(session)
        superuser = await superuser_repo.get_by_username(settings.auth.superuser_username)
        if not superuser:
            await superuser_repo.create_superuser(
                settings.auth.superuser_username,
                settings.auth.superuser_password
            )
    yield
    # shutdown
    await db_helper.dispose()


app = FastAPI(lifespan=lifespan, debug=True)

uvicorn_access = logging.getLogger("uvicorn.access")
uvicorn_access.disabled = True
uvicorn.config.LOGGING_CONFIG = LOGGING
origins = ["*"]


app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=origins,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(
    LoggingMiddleware
)

app.include_router(
    api_router
)


if __name__ == '__main__':
    uvicorn.run(
        'main:app',
        host=settings.run.host,
        port=settings.run.port,
        reload=True
    )
