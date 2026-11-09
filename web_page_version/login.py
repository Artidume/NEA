#logto (API) setup
from logto import LogtoClient, LogtoConfig, Storage 
from flask import session
from typing import Union
#http request setup
import urllib3
from urllib.parse import urlencode #used for post request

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
        appId="3v9qbddo8d3wn1bjenik5",
        appSecret="fc2TfDMEESB4fNq8kdo0Y53tbSAucnuU",
    ),
    storage=SessionStorage()
)
#for ease of access, auth string is commented below
#  M3Y5cWJkZG84ZDN3bjFiamVuaWs1OmZjMlRmRE1FRVNCNGZOcThrZG8wWTUzdGJTQXVjbnVV
#it can be generated via the pseudocode below
#base64_encode("3v9qbddo8d3wn1bjenik5:fc2TfDMEESB4fNq8kdo0Y53tbSAucnuU")

def get_access_token():
    #BUT FIRST, POST REQUEST TO GET A TOKEN!
    #get all required args for request (see https://openapi.logto.io/authentication)
    encoded_args = urlencode({"grant_type":"client_credentials","client_id":"3v9qbddo8d3wn1bjenik5","client_secret":"fc2TfDMEESB4fNq8kdo0Y53tbSAucnuU","resource":"https://xm74wx.logto.app/api","scope":"all"})
    print(encoded_args,'\n')
    URL_POST = "https://xm74wx.logto.app/oidc/token"+encoded_args
    header_POST = {"Content-Type": "application/x-www-for-urlencoded"}
    response = urllib3.request("POST", URL_POST, headers=header_POST)
    print(response.data)
#FIX. current respone is
#b'{"code":"oidc.invalid_request","message":"Request is invalid.","error":"invalid_request","error_description":"unrecognized route or not allowed method (POST on /tokengrant_type=client_credentials&client_id=3v9qbddo8d3wn1bjenik5&client_secret=fc2TfDMEESB4fNq8kdo0Y53tbSAucnuU&resource=https:/xm74wx.logto.app/api&scope=all)"}'
#important part:
#unrecognized route or not allowed method (POST on /tokengrant_type=client_credentials&client_id=3v9qbddo8d3wn1bjenik5&client_secret=fc2TfDMEESB4fNq8kdo0Y53tbSAucnuU&resource=https:/xm74wx.logto.app/api&scope=all)


def get_user_data(userId):
    URL = "https://xm74wx.logto.app/api/users/"+userId
    ACCESS_TOKEN = "fc2TfDMEESB4fNq8kdo0Y53tbSAucnuU"
    
    #setup connection manager
    http=urllib3.PoolManager()
    
    '''
    connection_manager.request("{method (GET,POST, etc)}","{url}", then any other "HTTP Verb"s, like the header.)
    
    To Make A Header:
    connection_manager.request() etc etc. then, after the url:
    headers = {"X-Something":"value","Y-Something":"value"}
     
    The headers come in as a dictionary object, which is converted by urllib3 to a json file (doesnt matter to us right now)
    
    To do Cookies:
    
    etc etc,
    headers = {"Cookie": "session=f3efe9db; id=30"}
    
    Seperate each key-value pair with a semicolon, all in one string within the Cookie header.

    See websites_used.txt -> urllib3 documentation for more details.
    '''
    token=get_access_token()
    if token is None: #i haven't figured it out yet :p
        return 0 #exit
    
    response = http.request("GET",URL, headers={"Authorization": f"Bearer {ACCESS_TOKEN}"})
    print(response.data)

get_user_data("0g4sv4wv9a35")