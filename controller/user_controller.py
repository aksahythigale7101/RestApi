from flask import request

from Model.user_model import USERMODEL
from app import app  # app is file name and seocnd app is variable name


@app.route("/user/signup")
def signuP():
    return 'this is signup page !'


@app.route("/Table/Employee")
def ReadData():
    return USERMODEL().GETFUNCTION()


@app.route("/Table/IDATA", methods=['POST'])
def InsertData():
    # print(request.form)
    return USERMODEL().user_addone_model(request.form)


@app.route("/Table/UDATA", methods=['PUT'])
def UpdateData():
    # print(request.form)
    return USERMODEL().user_update_model(request.form)


@app.route("/Table/DDATA", methods=['DELETE'])
def DeleteData():
    # print(request.form)
    return USERMODEL().user_delete_model(request.form)


@app.route("/deluser/<int:EmpId>", methods=['DELETE'])
def DeleteData1(EmpId):
    return USERMODEL().user_delete_model(request.form, EmpId)


@app.route("/user/patch/<Id>", methods=["PATCH"])
def PatchData(Id):
    # print(Id)
    return USERMODEL().user_patch_model(request.form, Id)


@app.route("/pagination/limit/<limit>/page/<page>", methods=["GET"])
def Pagination(limit, page):
    # print(limit,page)
    return USERMODEL().user_filter_model(limit, page)
