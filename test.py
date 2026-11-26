from flask import *
# intialize the application
app = Flask(__name__)
# define your route/endpoint
@app.route('/api/home')
# Define your function
def home () :
    return  'welcome home'

# define your route /endpoint
@app.route('/api/services')
# define function   
def services() :
    return 'welcome to our services'

# create an end point called /api/about
@app.route('/api/about')
# define function
def about() :
    return 'welcome to about page'

# flask application
@app.route('/api/contact')
# define function
def contact() :
    return 'contact our school'

# flask application
@app.route('/api/doctors')
# define function
def doctors () :
    return 'Meet our doctors'

# flask application
@app.route('/api/patients')
# define function
def patients () :
    return 'welcome our patients'

# flask application
@app.route('/api/menu')
# define function
def menu() :
    return 'Here is our food menu'

# flask application
@app.route('/api/orders')
# define function
def orders() :
    return 'placae your food orders here'









# run the application
app.run (debug = True)