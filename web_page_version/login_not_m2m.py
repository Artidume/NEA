from logto import LogtoClient, LogtoConfig, Storage
from flask import session
from typing import Union
import flask

class SessionStorage(Storage):
    def get(self,key: str) -> Union[str,None]:
        return session.get(key,None)

    def set(self,key: str, value: Union[str,None]) -> None:
        session[key]= value

    def delete(self, key:str) -> None:
        session.pop(key,None)

client = LogtoClient(
    LogtoConfig(
        endpoint="https://xm74wx.logto.app/",
        appId="0qmjvzmv7wjrjna34h65h",
        appSecret="6jFBQOHadFqQ8d4jxYrcEz8wWTK3gHrY",
        storage= SessionStorage()
    )
)

