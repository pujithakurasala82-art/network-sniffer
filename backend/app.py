from flask import Flask, jsonify
from flask_cors import CORS
import threading
from sniffer import start_sniffing, captured_packets

app = Flask(__name__)
CORS(app)

@app.route("/packets", methods=["GET"])
def get_packets():
    return jsonify(captured_packets)

def run_sniffer():
    start_sniffing()

if __name__ == "__main__":
    thread = threading.Thread(target=run_sniffer)
    thread.daemon = True
    thread.start()

    app.run(host="0.0.0.0", port=5000)