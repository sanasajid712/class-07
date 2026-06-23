from flask import Flask, request, render_template

# Simple Flask setup jo browser ko file dhoondhne mein madad karega
app = Flask(__name__, static_folder='.', static_url_path='')

@app.route('/')
def load_home():
    # Ye templates folder ke andar se index.html ko browser par open karega
    return render_template('index.html')

@app.route('/submit-form', methods=['POST'])
def get_form_data():
    # Form se input variables receive kiye
    student_name = request.form.get('username')
    student_email = request.form.get('useremail')
    
    # Python terminal console mein text data print hoga
    print("\n=========================================")
    print("      NEW DATA RECEIVED SUCCESSFULLY     ")
    print("=========================================")
    print("User Name: " + str(student_name))
    print("User Email: " + str(student_email))
    print("=========================================\n")
    
    # Form submit hone ke baad response message display hoga
    return f"<h1>Thank you {student_name}!</h1><p>Your subscription request for {student_email} has been handled by Python.</p>"

if __name__ == '__main__':
    app.run(debug=True)

