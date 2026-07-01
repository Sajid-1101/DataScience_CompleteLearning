from flask import Flask, render_template,request,jsonify

# by default static_folder = static, but we can change it name

app = Flask(__name__, static_folder='assets',   static_url_path='/files')

@app.route("/")
def hello_world():
    return "<p>HEllo, world!</p>"

@app.route("/about")
def about():
    return render_template('index.html')

@app.route("/contact")
def contact():
    return render_template('contact.html')

@app.route("/jinja")
def jinja():
    name = "Sajid"
    lang = ["Python",'c++','js']
    html = '<h3> using safe features </h3>'
    return render_template('jinja.html',name = name,language = lang,html = html)

@app.route("/form",methods=['GET','POST'])
def form():
    if request.method == 'POST':
        name = request.form["name"]
        password = request.form["password"]
        print(f'Name : {name} Password : {password}')
        return "<b>Thanks for submitting the form.</b>"
    return render_template('form.html')

@app.route("/inherit")
def inherit():
    # also query 
    name = request.args.get('name',default='unnamed')
    lang = request.args.get('lang',default='Python')
    print(name, lang)
    return render_template('child.html')

@app.route("/api")
def api(): 
    data = {'output': 45,'Accuracy': 98.32}
    return jsonify(data), 200


if __name__ == "__main__":
    app.run(debug=True)