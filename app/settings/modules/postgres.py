from pydantic import BaseModel, SecretStr


class PostgresSettings(BaseModel):
    host: str = "localhost"
    port: int = 5432
    database: str
    user: str
    password: SecretStr

    @property
    def dsn(self) -> str:
        return (
            f"postgresql+asyncpg://{self.user}:{self.password.get_secret_value()}"
            f"@{self.host}:{self.port}/{self.database}"
        )
