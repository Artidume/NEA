from flask import Flask, render_template, request, redirect, session,url_for
import main_WEB
from rundatabases import * #add database functionality

#init webserver
app=Flask(__name__)
app.secret_key="!(*%kjHKJHF)FLJKFD"

@app.route("/")
def index(): #authenticated means the user has signed in. if True, they have. 
    return render_template("index.html",logged_in=session["logged_in"])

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

@app.route("/sign-up", methods=["GET","POST"])
def deal_with_data():
    if request.method=="POST":
        session.permanent=False
        username = request.form["username"]
        password = request.form["password"]
        invalid=False
        result=check_validity_of_user(username,password)
        if result[0]==False: 
            invalid=True
            error=result[1]
            return render_template("/account_stuffs/invalid_signup.html",error=error)
        session["name"]=username
        session["password"]=password
        add_user(username,password)
        session["logged_in"]=True
        return redirect(url_for('index')) # go back to root
    else: #GET
        return render_template("/account_stuffs/signup.html")

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method=="POST":
        username=request.form["username"]
        password=request.form["password"]
        result=get_user(username=username)
        if result==None: #if this user doesn't exist in database
            return render_template("/account_stuffs/invalid_signup.html",error="Sorry, we can not find your account in our database.")
        else:
            session["name"]=username
            session["password"]=password
            session["logged_in"]=True
            return redirect(url_for('index'))
    else:
        return render_template("/account_stuffs/login.html")

@app.route("/sign-out")
def signout():
    #remove all account data from session
    session["name"]=None
    session["password"]=None
    session["logged_in"]=None
    #then go back to main
    return redirect(url_for('index'))

@app.route("/view-programs")
def the_big_one():
    if session["logged_in"] != True: #need to have an account to access programs
        return redirect(url_for('index')) 
    
    programs_short=get_programs_short() #only gets names and program IDs (show names to user, keep IDs for later ;>)
    return render_template("view_programs.html",programs_short=programs_short)
    

#session.clear() clears session. thanks to w3 schools

app.run(debug=True, port=5000) #run server