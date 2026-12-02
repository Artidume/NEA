from flask import Flask, render_template, request, redirect, session,url_for
import main_WEB
from rundatabases import * #add database functionality

"""
TODO:
- Adding programs to database !!DONE!!
"""

#init webserver
app=Flask(__name__)
app.secret_key="!(*%kjHKJHF)FLJKFD"
app.config["SESSION_PERMANENT"]=False #don't save sessions after closing tab

@app.route("/")
def index(): #authenticated means the user has signed in. if True, they have. 
    if session.get("logged_in")!=None: #session.get(logged_in) is a better method than session["logged_in"], since it responds None when it isn't found. 
        return render_template("index.html",logged_in=session["logged_in"])
    else:
        return render_template("index.html",logged_in=False)

@app.route("/output",methods=["POST","GET"])
def read_form():
    """
    This URL can be reached in two ways.
    - from the "/program", in which case it will use the POST method, giving the data as request.form
    - from "/view-programs", in which case it will use a query in the URL to point to the ID.
    """
    data=request.form
    try:
        if data["debug_flag"] == "True":
            debug_flag=True
        else:
            debug_flag=False
    except:
        debug_flag=False

    #bool(DICTIONARY) returns whether the dictionary (request.form) has anything in it or not.
    if bool(data):
        program=data["program"]
        if data.get("send_program_to_database")=="True": #only shows up if user is logged in, so no need to verify.
            program_name = data["program_name"]
            username=session["name"]
            result=add_program(program,program_name,username=username) #store any error/success message
            if "ERROR" in result: #handle error in adding the program
                return render_template("output_program.html",output=result)
    else: #else, assume reached from "view-programs"
        ID = request.args.get("programID")
        program=get_program(ID)
        print(program)
        program = program.replace("\\n","\n") #janky fix
        program=program.replace("\\r","")#remove \r (carriage return)

        if program is None: #program not found will return None
            return render_template("output_program.html",output="INVALID PROGRAM ID")
    
    return render_template("output_program.html",output=main_WEB.run_program(debug_flag,program))

@app.route("/program", methods=["GET"])
def fill_out_form():
    logged_in=session.get("logged_in")
    if logged_in==None:
        logged_in=False
    return render_template("input_program.html",logged_in=logged_in)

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
    session.clear()


    #go back to main page
    return redirect(url_for('index'))

@app.route("/view-programs")
def the_big_one():
    if session["logged_in"] != True: #need to have an account to access programs
        return redirect(url_for('index')) 
    
    programs_short=get_programs_short() #only gets names and program IDs (show names to user, keep IDs for later ;>)
    return render_template("view_programs.html",programs_short=programs_short)
    


app.run(debug=True, port=5000,host="0.0.0.0") #run server