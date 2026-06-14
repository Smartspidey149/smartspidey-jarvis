from flask import Flask
import platform
import psutil

app = Flask(__name__)

@app.route("/")
def home():

    cpu = psutil.cpu_percent()
    ram = psutil.virtual_memory()
    disk = psutil.disk_usage('/')

    return f"""
    <h1>JARVIS CONTROL CENTER</h1>

    <hr>

    <h2>System Information</h2>

    <p><b>Hostname:</b> {platform.node()}</p>
    <p><b>System:</b> {platform.system()}</p>
    <p><b>Release:</b> {platform.release()}</p>

    <hr>

    <h2>Live Monitoring</h2>

    <p><b>CPU Usage:</b> {cpu}%</p>
    <p><b>RAM Usage:</b> {ram.percent}%</p>
    <p><b>Disk Usage:</b> {disk.percent}%</p>

    <hr>

    <h2>Controls</h2>

    <a href="/status">
        <button>System Status</button>
    </a>

    <a href="/notes">
        <button>Show Notes</button>
    </a>

    <a href="/memories">
        <button>Show Memories</button>
    </a>
    """

@app.route("/status")
def status():

    return f"""
    <h1>LAB STATUS</h1>

    <p>Hostname: {platform.node()}</p>
    <p>System: {platform.system()}</p>
    <p>Release: {platform.release()}</p>

    <a href="/">Back</a>
    """

@app.route("/notes")
def notes():

    try:
        with open("/home/smartspidey/notes.txt","r") as file:
            content = file.read()

    except:
        content = "No notes found."

    return f"""
    <h1>JARVIS NOTES</h1>

    <pre>{content}</pre>

    <a href="/">Back</a>
    """

@app.route("/memories")
def memories():

    try:

        with open("memory.txt", "r") as file:
            content = file.read()

    except:

        content = "No memories found."

    return f"""
    <h1>JARVIS MEMORIES</h1>

    <pre>{content}</pre>

    <a href="/">Back</a>
    """

app.run(host="0.0.0.0", port=5000)
