
mkdir templates 
python3 scaffold.py mainforum title
python3 scaffold.py forum mainforum_id:references title description
python3 scaffold.py topic forum_id:references title content user_id:references
python3 scaffold.py message topic_id:references title content user_id:references
