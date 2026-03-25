from flask import Flask, render_template, request, redirect, url_for
import os

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        if 'register' in request.form:
            name = request.form['name']
            if name:
                # Store name for registration
                with open('session.txt', 'w') as f:
                    f.write(name)
                # Run dataset creation
                os.system('python dataset.py')
                return render_template('index.html', message=f"Registered {name} successfully!")
        
        elif 'recognize' in request.form:
            # Run recognition
            os.system('python recognition.py')
            # Read recognition result
            with open('recognise.txt', 'r') as f:
                name2 = f.read()
            if name2 == "Unknown Detected":
                return render_template('index.html', recognition_message="Unknown Detected")
            else:
                return render_template('index.html', recognition_message=f"Recognized as: {name2}")
    
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)