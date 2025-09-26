from pydantic import BaseModel, SecretStr


class RedisSettings(BaseModel):
    host: str = "localhost"
    port: int = 6379
    username: str
    password: SecretStr

    def dsn(self, *, database: int) -> str:
        return (
            f"redis://{self.username}:{self.password.get_secret_value()}"
            f"@{self.host}:{self.port}/{database}"
        )
