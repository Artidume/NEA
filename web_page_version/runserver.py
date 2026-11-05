from flask import Flask, render_template, request,redirect,session
import main_WEB
from logto import LogtoClient, LogtoConfig, Storage
from typing import Union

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




#init webserver
app=Flask(__name__)
app.secret_key="!(*%kjHKJHF)FLJKFD"

@app.route("/")
def index(): #authenticated means the user has signed in. if True, they have. 
    return render_template("index.html",isAuthenticated=client.isAuthenticated())

@app.route("/output",methods=["POST"])
def read_form():
    data=request.form
    try:
        if data["debug_flag"] == "True":
            debug_flag=True
        else:
            debug_flag=False
    except:
        debug_flag=False
    
    return render_template("output_program.html",output=main_WEB.run_program(debug_flag,data["program"]))

@app.route("/program", methods=["GET"])
def fill_out_form():
    return render_template("input_program.html")

@app.route("/program-debug", methods=["GET"])
def fill_out_but_debug_this_time_now_wow_okay_cool_thanks_okay_awesome_cheers_mate():
    return render_template("input_program_debug.html")

@app.route("/output-debug",methods=["POST"])
def output_debug():
    data=request.form
    #print(data["program"])
    output=main_WEB.run_program(True,data["program"])
    #print(output)
    return render_template("output_program.html",output=output)

@app.route("/return")
async def callback():
    try:
        await client.handleSignInCallback(request.url)
        return redirect("/")
    except Exception as e:
        return "Error: "+str(e)

@app.route("/sign-in")
async def sign_in():
    #go to sign in url
    return redirect(await client.signIn(
        redirectUri="http://10.11.101.90:5000/return"
    )) #redirectURI is where it gets sent AFTER sign-in.
@app.route("/sign-out")
async def sign_out(): 
    #signout, then send them back to "home" page
    return redirect(
        await client.signOut(postLogoutRedirectUri="http://10.11.101.90:5000/")
    )


app.run(debug=True,host="0.0.0.0", port=5000) #run server