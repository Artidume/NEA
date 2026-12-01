import sqlite3
"""
DATABASE is named users.db
TABLES:
users: userID, username, encrypted_password. Primary Key userID
programs: programID, program, userID, program_name (programs.userID references users.userID). Primary Key programID


METHODS:
add_user(username, password)
get_user(**kwargs) userID or username, or both.
add_program(program,program_name, **kwargs) userID, username, or both.
get_program(programID)
_get_all_users()
_get_all_programs()
_reset_database()
_init_database()
"""

#connect to the databases 
def encrypt_password(password):
    return password #need to pick an encryption algorithm
def decrypt_password(password):
    return password #need to implement decryption algorithm

def check_validity_of_user(username,password):
    if len(password)<8:
        return False,"Sorry, this password too short. It must be 8 or more characters in length."  
    
    #check the username is not already in use
    users_conn=sqlite3.connect("web_page_version/databases/users.db")
    users_cur = users_conn.cursor()
    users_cur.execute(f"SELECT * FROM users WHERE username='{username}'")
    result=users_cur.fetchall()
    #print(result)
    if len(result)!=0:
        return False, "Sorry, this username already in use."
    
    return True, "no error"

def add_user(username,password):
    encrypted_password=encrypt_password(password)
    users_conn = sqlite3.connect("web_page_version/databases/users.db") #connect to database 
    user_cur = users_conn.cursor() #setup for instruction
    try:
        user_cur.execute(f"INSERT INTO users(username, encrypted_password) VALUES {username,encrypted_password}") #sql command: INSERT INTO users(username, encrypted_password) VALUES ({username},{encrypted_password});   I am using "{}" to represent plugging in the parameter.
        users_conn.commit()
        failed=False
    except sqlite3.IntegrityError: #assume this means invalid username
        failed=True
    finally:
        #cleanup
        user_cur.close()
        users_conn.close()    
    if failed:
        return "ERROR: Username already in use." #deal with this in runserver.py
    else:
        return "User added successfully."
        
def get_user(**kwargs): #ARGS: userID, username. SUPPLY ONE OR BOTH OF THESE
    
    #this line below is taken and adapted from stackoverflow. all else is my own code. see websites_used.txt
    username = kwargs.get("username",None) #if no username, value is None
    userID = kwargs.get("userID",None) 
    #print(username,userID)
    if username is not None: #if username is supplied, use that 
        #setup access to database
        conn = sqlite3.connect("web_page_version/databases/users.db") 
        cur = conn.cursor() #runs the sql instructions
        cur.execute(f"SELECT * FROM users WHERE username='{username}'") #NOTE: the ' character is necessary. remember you're passing the sql instruction in as a string. it doesn't know
        result =cur.fetchone() #since only one record has this username, I do not need to "fetchall".
    
        #cleanup
        cur.close()
        conn.close()
    
        return result
    elif userID is not None: #if username is not supply try with the id
        #setup access to database
        conn = sqlite3.connect("web_page_version/databases/users.db") 
        cur = conn.cursor() #runs the sql instructions
        cur.execute(f"SELECT * FROM users WHERE userID={userID}")
        result=cur.fetchone()

        #cleanup
        cur.close()
        conn.close()
    
        return result
    else:
        return "ERROR: MISSING ARGS. Args are userID, username."

def add_program(program, program_name, **kwargs): #the kwarg (keyword argument) can be username="<user>", or the userID.
    #using kwargs makes it easier to use either userID or their username.
    username=kwargs.get("username",None)
    userID=kwargs.get("userID", None)
    if program_name.strip()=="":
        return "ERROR: Must provide a name for your program."
    if username is not None: #use users table to find ID then work with that
            conn=sqlite3.connect("web_page_version/databases/users.db")
            cur=conn.cursor()
    
            cur.execute(f"SELECT userID FROM users WHERE username='{username}'")
            result=cur.fetchone()
            print(result)
            if result is not None:
                userID=int(result[0])
            else:
                pass #COULD turn userID to nothing, but that would conflict with the supplied userID, and I think that should take priority.
            #cleanup
            cur.close()
            conn.close()    
    if userID is not None: 
        conn=sqlite3.connect("web_page_version/databases/users.db")
        cur=conn.cursor()

        try:
            cur.execute(f"INSERT INTO programs(program,program_name,userID) VALUES {program,program_name,userID}") #insert it
            conn.commit() #commit insertion
        except sqlite3.IntegrityError: #error occurs when trying to insert a program with the same name as one already in program.
            cur.execute(f"SELECT programID FROM programs WHERE program_name='{program_name}'")
            program_id=cur.fetchone()[0] #get programID to update

            #update the program in the database
            cur.execute(f"UPDATE programs SET program='{program}' WHERE programID={program_id}")
            conn.commit()
        
            

        finally:
            #cleanup
            cur.close()
            conn.close()  
        
        return "Program added successfully."
    else:
        return "ERROR: No UserID found. Check the username or userID supplied."



def get_program(programID): #returns tuple with one item (program plaintext)
    conn = sqlite3.connect("web_page_version/databases/users.db")
    cur=conn.cursor()
    cur.execute(f"SELECT program FROM programs WHERE programID='{programID}'")
    result=cur.fetchone() #returns tuple :O
    if result is None: #if result is empty
        #cleanup
        cur.close()
        conn.close()
        return None
    program = result[0]
    #cleanup
    cur.close()
    conn.close()

    return program
def get_programs_short():
    conn=sqlite3.connect("web_page_version/databases/users.db")
    cur= conn.cursor()
    cur.execute("SELECT program_name, programID, users.username from programs,users WHERE programs.userID = users.userID")
    result=cur.fetchall() #list of tuples (<program_name>,<programID>)
    
    #cleanup
    cur.close()
    conn.close()

    return result

def _get_all_programs():
    conn = sqlite3.connect("web_page_version/databases/users.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM programs")
    result = cur.fetchall()
    
    #cleanup
    cur.close()
    conn.close()

    return result

def _get_all_users(): #output is an array of tuples
    conn = sqlite3.connect("web_page_version/databases/users.db")
    cur= conn.cursor()
    cur.execute("SELECT * FROM users")
    result = cur.fetchall() #returns as an array of tuples
    conn.commit()

    #cleanup
    cur.close()
    conn.close()

    return result
def _reset_database():
    conn=sqlite3.connect("web_page_version/databases/users.db")
    cur = conn.cursor()
    #delete both tables
    cur.execute("DROP TABLE users") #sql DROP TABLE users.users
    cur.execute("DROP TABLE programs") #sql DROP TABLE users.programs
    conn.commit()

    #cleanup
    cur.close()
    conn.close()
    
    #make the tables again
    init_database()

def init_database(): #FINISH ME RAHHHHHHHHHHHHHHHHHHHHHHHHGHGHGJHGJHGJHGKJHGKJHGKJHGKJHGKJHGKJHG!
    conn= sqlite3.connect("web_page_version/databases/users.db")

    #create cursors for the databases - these will be what do SQL commands, which are then committed with conn_{users/programs}.commit() 
    cursor = conn.cursor()

    #init users
    cursor.execute("CREATE TABLE IF NOT EXISTS users (userID INTEGER, username TEXT UNIQUE, encrypted_password TEXT, PRIMARY KEY(userID AUTOINCREMENT))")
    #init programs
    cursor.execute("CREATE TABLE IF NOT EXISTS programs (programID INTEGER, program TEXT, userID INTEGER, program_name TEXT UNIQUE, FOREIGN KEY (userID) REFERENCES users(userID) PRIMARY KEY(programID AUTOINCREMENT))") #NOTE: programs will be stored as the plaintext to be decoded later
    conn.commit() #commit changes to database

    #exit process, close everything 
    cursor.close()
    conn.close()


if __name__=="__main__": #debug databases within this.
    init_database()
    _reset_database()
    #add_user("john","passwordman")
    #print(add_program("HALT",userID=1))
    #print(add_program("OUT #2\n HALT", username="john"))
    #print(add_program("LDR R1, #2\n OUT r1\nHALT", username="notJohn"))
    #print(_get_all_programs())
    #print(_get_all_users())
    print(_get_all_programs())
    print(_get_all_users())
    print(add_program("programprogram","namename",userID=2))
    print(_get_all_programs())
    print(add_program("programprogram TWO (two) {two}","namename",userID=2))
    print(_get_all_programs())
    pass