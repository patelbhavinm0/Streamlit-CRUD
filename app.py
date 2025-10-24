import streamlit as st
import mysql.connector as mysql

st.title("CRUD using Streamlit")


def getConnection():
    return mysql.connect(
    host = "localhost",
    user = "root",
    password = "Bhavin1997",
    database="CRUD_Streamlit")


def get_users():
    mydb = getConnection()
    mycursor = mydb.cursor(dictionary=True)
    mycursor.execute("select * from user") 
    users = mycursor.fetchall()
    mycursor.close()
    mydb.close()
    return users

def delete_user(id):
    mydb = getConnection()
    mycursor = mydb.cursor()
    mycursor.execute("delete from user where id = %s", (id,)) 
    mydb.commit()
    mycursor.close()
    mydb.close()

def add_user(name, email):
    mydb = getConnection()
    mycursor = mydb.cursor()
    sql = "insert into user(name, email) values(%s, %s)"
    value = (name, email)
    mycursor.execute(sql, value)
    mydb.commit()
    mycursor.close()
    mydb.close()

def update_user(id, name, email):
    mydb = getConnection()
    mycursor = mydb.cursor()
    sql = "update user set name = %s, email = %s where id = %s"
    val = (name, email, id)
    mycursor.execute(sql, val)
    mydb.commit()
    mycursor.close()
    mydb.close()

st.title("my web app")


with st.form("form_add_user"):
    st.write("please fill out all the required fields")
    
    name = st.text_input("enter name", key="name")
    email  = st.text_input("enter email", key="email")

    submitted = st.form_submit_button("submit")
    if submitted:
        if not name.strip() or not email.strip():
           st.error("both name and email are required")
        
        else:                     
            add_user(name.strip(), email.strip())
            st.success("record added successfully")

users = get_users()

if users:
    for user in users:
        col1, col2, col3, col4, col5 = st.columns([1,3,4,2,2])

        col1.write(user["id"])
        col2.write(user["name"])
        col3.write(user["email"])

        update_btn = col4.button("update" ,key=f"update_{user['id']}")
        delete_btn = col5.button("delete" ,key=f"delete_{user['id']}")

        if update_btn:
            st.session_state["edit_user"] = user
           
        if delete_btn:
            delete_user(user["id"])
            st.rerun()

    if "edit_user" in st.session_state:
        st.subheader(f"edit user {st.session_state['edit_user']['id']}")

        user = st.session_state["edit_user"]

        # with st.form(f"form_update_user_{user['id']}"):
        with st.form(f"form_update_user"):
            new_name = st.text_input("edit name", user["name"])
            new_email = st.text_input("edit email", user["email"])
            edited = st.form_submit_button("edit")
         
            if edited:
                if not new_email.strip() or not new_name.strip():
                    st.error("both name and email are required")
                
                else:
                    update_user(user['id'], new_name.strip(), new_email.strip())
                    st.success("record updated successfully.")
                    st.session_state.pop("edit_user")
                    st.rerun()

else:
    st.info("Add user first....")