# app.py
from flask import Flask, request, jsonify
import threading
from Plugins.functions import Functions
import logging

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)

# Global event to signal all bombers to stop
stop_event = threading.Event()

def run_bomber(choice, number, count, stop_event):
    """Run the bomber in a background thread."""
    try:
        Functions.start(choice, number, count, stop_event=stop_event)
        logging.info(f"Bomber finished for {number}, choice={choice}, count={count}")
    except Exception as e:
        logging.error(f"Bomber error: {e}")

@app.route('/bomb', methods=['POST'])
def bomb():
    data = request.get_json()
    if not data:
        return jsonify({"error": "Missing JSON body"}), 400

    choice = data.get('choice')
    number = data.get('number')
    count = data.get('count', 10)

    if choice not in ['sms', 'call']:
        return jsonify({"error": "choice must be 'sms' or 'call'"}), 400
    if not number or not isinstance(number, str) or not (number.isdigit() and len(number)==10 and number.startswith('9')):
        return jsonify({"error": "number must be a 10‑digit string starting with 9"}), 400
    try:
        count = int(count)
        if count < 0:
            raise ValueError
    except:
        return jsonify({"error": "count must be a non‑negative integer"}), 400

    # Clear the stop event so this new run is not stopped by a previous /stop call
    stop_event.clear()

    # Start the bomber in a separate thread
    thread = threading.Thread(target=run_bomber, args=(choice, number, count, stop_event))
    thread.daemon = True
    thread.start()

    return jsonify({"message": "Bombing started", "choice": choice, "number": number, "count": count}), 202

@app.route('/stop', methods=['POST'])
def stop():
    """Stop the currently running infinite bomber (if any)."""
    stop_event.set()
    return jsonify({"message": "Stop signal sent"}), 200

@app.route('/keep-alive', methods=['GET'])
def keep_alive():
    return "OK", 200

@app.route('/health', methods=['GET'])
def health():
    return "Healthy", 200

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)