from flask import Flask, render_template, request  # Flask functions
from collections import Counter                   # For word frequency
import string                                     # For removing punctuation

app = Flask(__name__)  # Initialize your Flask app

# Home page route
@app.route('/')
def index():
    return render_template('index.html')

# Analyze route (handles form submission)
@app.route('/analyze', methods=['POST'])
def analyze():
    text = request.form['text']  # Get text from form

    # Clean and process text
    translator = str.maketrans('', '', string.punctuation)
    cleaned_text = text.translate(translator).lower()  # remove punctuation and lowercase

    words = cleaned_text.split()              # Split into words
    word_counts = Counter(words)              # Count word frequencies

    sorted_words = word_counts.most_common()  # Sort by frequency

    # Prepare top 5 words for chart (optional)
    top_words = sorted_words[:5]
    labels = [word for word, count in top_words]
    values = [count for word, count in top_words]

    # Send results to result.html
    return render_template('result.html',
                           word_counts=sorted_words,
                           labels=labels,
                           values=values)

if __name__ == '__main__':
    app.run(debug=True)
