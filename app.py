from flask import Flask, render_template, jsonify, request, session, flash, redirect, url_for
from collections import defaultdict

app = Flask(__name__)
app.secret_key = 'dev-secret'

POLL = {
    'question': 'Which frontend framework do you prefer?',
    'options': ['React', 'Vue', 'Angular', 'Svelte']
}
VOTES = defaultdict(int)

@app.route('/')
def index():
    return render_template('index.html', title='Online Poll', poll=POLL)

@app.get('/api/poll')
def get_poll():
    return jsonify(POLL)

@app.post('/api/poll/vote')
def poll_vote():
    data = request.get_json(force=True) or {}
    option = data.get('option')
    if option not in POLL['options']:
        return jsonify({'error': 'Invalid option'}), 400
    if session.get('poll_voted'):
        flash('You already voted!', 'warning')
        return jsonify({'error': 'double'}), 429
    VOTES[option] += 1
    session['poll_voted'] = True
    return jsonify({'ok': True})

@app.get('/api/poll/results')
def poll_results():
    return jsonify({opt: VOTES[opt] for opt in POLL['options']})

if __name__ == '__main__':
    app.run(debug=True)
