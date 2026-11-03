import sqlite3
#connect to the databases 
def encrypt_password(password):
    return password #need to pick an encryption algorithm
def decrypt_password(password):
    pass
def add_user(username,password):
    encrypted_password=encrypt_password(password)
    users_conn = sqlite3.connect("web_page_version/databases/users.db") #connect to database 
    user_cur = users_conn.cursor() #setup for instruction
    try:
        user_cur.execute(f"INSERT INTO users(username, encrypted_password) VALUES {username,encrypted_password}") #sql command: INSERT INTO users(username, encrypted_password) VALUES ({username},{encrypted_password});   I am using "{}" to represent plugging in the parameter.
        users_conn.commit()
    except sqlite3.IntegrityError: #assume this means invalid username
        return "ERROR: Username already in use." #deal with this in runserver.py

    return "User added successfully."
def get_user(**kwargs): #ARGS: userID, username. SUPPLY ONE OR BOTH OF THESE
    #setup access to database
    conn = sqlite3.connect("web_page_version/databases/users.db") 
    cur = conn.cursor() #runs the sql instructions
    #this line below is taken and adapted from stackoverflow. all else is my own code. see websites_used.txt
    username = kwargs.get("username",None) #if no username, value is None
    userID = kwargs.get("userID",None) 
    print(username,userID)
    if username is not None: #if username is supplied, use that 
        cur.execute(f"SELECT * FROM users WHERE username='{username}'") #NOTE: the ' character is necessary. remember you're passing the sql instruction in as a string. it doesn't know
        result =cur.fetchone() #since only one record has this username, I do not need to "fetchall".
        return result
    elif userID is not None: #if username is not supply try with the id
        cur.execute(f"SELECT * FROM users WHERE userID={userID}")
        result=cur.fetchone()
        return result
    else:
        return "Give me something to work with, dummy!" 
#def add_program(program)

def init_databases(): #FINISH ME RAHHHHHHHHHHHHHHHHHHHHHHHHGHGHGJHGJHGJHGKJHGKJHGKJHGKJHGKJHGKJHG!
    conn_users = sqlite3.connect("web_page_version/databases/users.db")
    conn_programs = sqlite3.connect("web_page_version/databases/programs.db")

    #create cursors for the databases - these will be what do SQL commands, which are then committed with conn_{users/programs}.commit() 
    cursor_user = conn_users.cursor()
    cursor_programs = conn_programs.cursor()

    #init users
    cursor_user.execute("CREATE TABLE IF NOT EXISTS users (userID INTEGER, username TEXT UNIQUE, encrypted_password TEXT, PRIMARY KEY(userID AUTOINCREMENT))")
    conn_users.commit()

    #init programs
    cursor_programs.execute("CREATE TABLE IF NOT EXISTS programs (program_ID INTEGER)")



if __name__=="__main__": #debug databases within this.
    '''
    result= add_user("jonny","twojkljn")
    print(result)

    print(get_user(username="jonny"))
    #cursor_user.execute("SELECT * FROM users")
    #print(cursor_user.fetchall())
    cursor_user.execute("SELECT * FROM users")
    result = cursor_user.fetchall()
    print(f"Result: {result}")
    '''
    pass