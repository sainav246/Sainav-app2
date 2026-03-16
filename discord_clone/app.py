from flask import Flask, render_template, request, redirect, session
from flask_socketio import SocketIO, send, emit
import sqlite3
import os

app = Flask(**name**)
app.secret_key = "leafchatsecret"

socketio = SocketIO(app)

online_users = []

def init_db():
conn = sqlite3.connect("users.db")
c = conn.cursor()
c.execute("CREATE TABLE IF NOT EXISTS users (username TEXT, password TEXT)")
conn.commit()
conn.close()

@app.route("/")
def home():
if "user" in session:
return redirect("/chat")
return redirect("/login")

@app.route("/login", methods=["GET","POST"])
def login():

```
if request.method == "POST":

    user = request.form["username"]
    pw = request.form["password"]

    conn = sqlite3.connect("users.db")
    c = conn.cursor()

    c.execute("SELECT * FROM users WHERE username=? AND password=?", (user,pw))
    result = c.fetchone()

    conn.close()

    if result:
        session["user"] = user
        return redirect("/chat")

return render_template("login.html")
```

@app.route("/register", methods=["GET","POST"])
def register():

```
if request.method == "POST":

    user = request.form["username"]
    pw = request.form["password"]

    conn = sqlite3.connect("users.db")
    c = conn.cursor()

    c.execute("INSERT INTO users VALUES (?,?)",(user,pw))

    conn.commit()
    conn.close()

    return redirect("/login")

return render_template("register.html")
```

@app.route("/chat")
def chat():

```
if "user" not in session:
    return redirect("/login")

return render_template("chat.html", username=session["user"])
```

@app.route("/logout")
def logout():
session.pop("user", None)
return redirect("/login")

@socketio.on("connect")
def connect():
user = session.get("user")

```
if user and user not in online_users:
    online_users.append(user)

emit("user_list", online_users, broadcast=True)
```

@socketio.on("disconnect")
def disconnect():
user = session.get("user")

```
if user in online_users:
    online_users.remove(user)

emit("user_list", online_users, broadcast=True)
```

@socketio.on("message")
def handle(msg):
user = session.get("user","User")
send(user + ": " + msg, broadcast=True)

if **name** == "**main**":
init_db()
port = int(os.environ.get("PORT", 3000))
socketio.run(app, host="0.0.0.0", port=port)
