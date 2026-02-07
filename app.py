from flask import Flask, render_template, request, redirect, url_for
app = Flask(__name__)
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        # Xử lý đăng nhập ở đây (ví dụ: kiểm tra cơ sở dữ liệu)
        return redirect(url_for('dashboard'))
    return render_template('login.html')
@app.route('/dashboard')
def dashboard():
    return "Welcome to the dashboard!"
if __name__ == '__main__':
    app.run(debug=True)