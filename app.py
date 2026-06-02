from flask import Flask, render_template, request
app = Flask(__name__)

def leap_year(year):
    if year %400 == 0:
        return True
    elif year %100 == 0:
        return False
    elif year %4 == 0:
        return True
    else:
        return False
    
@app.route('/', methods = ['GET', 'POST'])
def index():
    result = None
    input_year = None
    if request.method == 'POST':
        input_year = int(request.form.get('year'))
        result = leap_year(input_year)
    return render_template('index.html', result=result, input_year=input_year)

if __name__ == '__main__':
    app.run(debug=True)


