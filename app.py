from flask import Flask, render_template, request, session
import os
from yourappdb import query_db, get_db
from flask import g

app = Flask(__name__)
app.secret_key="any string"
def init_db():
    with app.app_context():
        db = get_db()
        with app.open_resource('schema.sql', mode='r') as f:
            db.cursor().executescript(f.read())
        db.commit()
init_db()

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

@app.route("/")
def hello_world():
    user = query_db('select * from contacts')
    the_username = "anonyme"
    one_user = query_db('select * from contacts where first_name = ?',
                [the_username], one=True)
    return render_template("hey.html", users=user, one_user=one_user, the_title="my title")
@app.route("/add_one_mainforum", methods=["GET","POST"])
def add_one_mainforum():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        one_user = query_db("insert into mainforum (title) values (:title)",hey)
        user = query_db('select * from mainforum')

        return render_template("mainforumform.html", mainforums=user, one_user=one_user, the_title="add new mainforum")


    user = query_db('select * from mainforum')
    one_user = query_db("select * from mainforum limit 1", one=True)
    return render_template("mainforumform.html", mainforums=user, one_user=one_user, the_title="add new mainforum")

@app.route("/add_one_forum", methods=["GET","POST"])
def add_one_forum():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesmainforum= query_db("select * from mainforum")

        one_user = query_db("insert into forum (mainforum_id,title,description) values (:mainforum_id,:title,:description)",hey)
        user = query_db('select * from forum')

        return render_template("forumform.html", forums=user, one_user=one_user, the_title="add new forum", touslesmainforum=touslesmainforum)


    touslesmainforum= query_db("select * from mainforum")

    user = query_db('select * from forum')
    one_user = query_db("select * from forum limit 1", one=True)
    return render_template("forumform.html", forums=user, one_user=one_user, the_title="add new forum", touslesmainforum=touslesmainforum)

@app.route("/add_one_topic", methods=["GET","POST"])
def add_one_topic():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesforum= query_db("select * from forum")

        touslesuser= query_db("select * from user")

        one_user = query_db("insert into topic (forum_id,title,content,user_id) values (:forum_id,:title,:content,:user_id)",hey)
        user = query_db('select * from topic')

        return render_template("topicform.html", topics=user, one_user=one_user, the_title="add new topic", touslesforum=touslesforum, touslesuser=touslesuser)


    touslesforum= query_db("select * from forum")

    touslesuser= query_db("select * from user")

    user = query_db('select * from topic')
    one_user = query_db("select * from topic limit 1", one=True)
    return render_template("topicform.html", topics=user, one_user=one_user, the_title="add new topic", touslesforum=touslesforum, touslesuser=touslesuser)

@app.route("/add_one_message", methods=["GET","POST"])
def add_one_message():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslestopic= query_db("select * from topic")

        touslesuser= query_db("select * from user")

        one_user = query_db("insert into message (topic_id,title,content,user_id) values (:topic_id,:title,:content,:user_id)",hey)
        user = query_db('select * from message')

        return render_template("messageform.html", messages=user, one_user=one_user, the_title="add new message", touslestopic=touslestopic, touslesuser=touslesuser)


    touslestopic= query_db("select * from topic")

    touslesuser= query_db("select * from user")

    user = query_db('select * from message')
    one_user = query_db("select * from message limit 1", one=True)
    return render_template("messageform.html", messages=user, one_user=one_user, the_title="add new message", touslestopic=touslestopic, touslesuser=touslesuser)

