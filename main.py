from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime

app = Flask(__name__)

# Данные ученика
student_name = "Алексей"
class_name = "9А"
grades = [5, 4, 5, 3, 4]
history = []

def calculate_average():

    pass

@app.route('/')
def index():

    return render_template('index.html',student_name=student_name,class_name=class_name,grades=grades)

@app.route('/add_grade', methods=['GET', 'POST'])
def add_grade():
    global grades, history
    if request.method == 'POST':


        grade = int(request.form['grade'])
        grades.append(grade)
        return redirect(url_for('index'))
    return render_template('add_grades.html')

@app.route('/remove_last_grade')
def remove_last_grade():
    global grades, history

    from datetime import datetime
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")


    history.append(f'{date} removed {grades[-1]}')
    grades.pop(-1)
    return redirect(url_for('index'))

@app.route('/history')
def show_history():
    return render_template('history.html', history=history)

if __name__ == '__main__':
    app.run(debug=True)
