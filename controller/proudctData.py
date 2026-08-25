from app import app # app is file name and seocnd app is variable name


@app.route("/date/name")
def user_defined():
    return 'This is data and name !'
