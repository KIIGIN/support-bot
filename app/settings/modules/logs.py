from pydantic import BaseModel


class LogsSettings(BaseModel):
    level_name: str = "DEBUG"
    format: str = ("[%(asctime)s] #%(levelname)-8s %(filename)s:"
                   "%(lineno)d - %(name)s - %(message)s")
