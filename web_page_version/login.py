from logto import LogtoClient, LogtoConfig, Storage 
from flask import session
from typing import Union
import requests

#setup storage of user logins
class SessionStorage(Storage):
    def get(self, key: str) -> Union[str, None]:
        return session.get(key, None)

    def set(self, key: str, value: Union[str, None]) -> None:
        session[key] = value

    def delete(self, key: str) -> None:
        session.pop(key, None)


#the secret sauce down here. DON'T TOUCH!
client = LogtoClient(
    LogtoConfig(
        endpoint="https://xm74wx.logto.app/",
        appId="pmpjpu736pd082d62wj22",
        appSecret="Ps8KjQl9H7gprMroTXLulRhyH1iW52rk",
    ),
    storage=SessionStorage()
)
def get_user_data(userId):
    URL = f"https://xm74wx.logto.app/api/users{userId}"
    r=requests.get(url=URL)
    data=r.json()
    print(data)
    return data

get_user_data(1)