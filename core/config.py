from dotenv import load_dotenv
from pydantic import BaseModel, Field, PostgresDsn
from pydantic_settings import BaseSettings, SettingsConfigDict

load_dotenv()


class RunConfig(BaseModel):
    host: str = "0.0.0.0"
    port: int = 8000


class AuthConfig(BaseModel):
    superuser_username: str
    superuser_password: str


class ApiV1Prefix(BaseModel):
    prefix: str = "/v1"
    dm_prefix: str = "/dm"
    magnit_prefix: str = "/magnit"
    api_key_prefix: str = "/api_key"
    auth_prefix: str = "/auth"
    user_prefix: str = "/user"


class ApiPrefix(BaseModel):
    prefix: str = "/api"
    v1: ApiV1Prefix = ApiV1Prefix()


class DatabaseConfig(BaseModel):
    username: str
    password: str
    host: str
    port: str
    db: str

    @property
    def db_dsn(self):
        return f'postgresql+asyncpg://{self.username}:{self.password}@{self.host}:{self.port}/{self.db}'

    echo: bool = False
    echo_pool: bool = False
    pool_size: int = 50
    max_overflow: int = 10

    naming_convention: dict[str, str] = {
        "ix": "ix_%(column_0_label)s",
        "uq": "uq_%(table_name)s_%(column_0_N_name)s",
        "ck": "ck_%(table_name)s_%(constraint_name)s",
        "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
        "pk": "pk_%(table_name)s",
    }


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=('.env'),
        case_sensitive=False,
        env_nested_delimiter='__',
        env_prefix='APP__',
        env_file_encoding='utf-8',
    )
    run: RunConfig = RunConfig()
    auth: AuthConfig
    api: ApiPrefix = ApiPrefix()
    db: DatabaseConfig


settings = Settings()
