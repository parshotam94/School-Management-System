from flask import Flask, render_template, request, redirect, url_for
from student import Student

app = Flask(__name__)
s = Student()

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/new_admission', methods=['GET', 'POST'])
def new_admission():
    if request.method == 'POST':
        fname = request.form['fname']
        lname = request.form['lname']
        dob = request.form['dob']
        sclass = request.form['sclass']
        roll_no = s.new_admission(fname, lname, dob, sclass)
        return render_template('admission_success.html', roll=roll_no)
    return render_template('new_admission.html')

@app.route('/student_detail', methods=['GET', 'POST'])
def student_detail():
    if request.method == 'POST':
        roll = request.form['roll']
        data = s.get_student_detail(roll)
        if(data):
            return render_template('student_detail.html', data=data)
        else:
            return render_template('student_detail.html', error="No data found.")
    return render_template('student_detail.html')

@app.route('/cancel_admission', methods=['GET', 'POST'])
def cancel_admission():
    if request.method == 'POST':
        roll = request.form['roll']
        deleted = s.cancel_admission(roll)
        return render_template('cancel_result.html', deleted=deleted)
    return render_template('cancel_admission.html')

@app.route('/all_students')
def all_students():
    data = s.get_all_students()
    return render_template('all_students.html', students=data)

@app.route('/faq')
def help():
    return render_template('faq.html')

@app.route('/sign-up', methods=['GET', 'POST'])
def sign_up():
    if request.method == 'POST':
        fname = request.form.get('fname', '').strip()
        lname = request.form.get('lname', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')

        s.set_sign_up_details(fname, lname, email, password)
        return render_template('sign_up_success.html')

    # GET request will show the sign_up.html form
    return render_template('sign_up.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        user = s.get_login_info(email)

        print("DEBUG - User from DB:", user)
        if user:
            print("DEBUG - Password in DB:", repr(user['password']))
            print("DEBUG - Entered password:", repr(password))


        if user and user['password'] == password:
            return render_template('login_success.html')

        return render_template('login.html', error="Invalid email or password")

    return render_template('login.html')


if __name__ == '__main__':
    app.run(debug=True)
