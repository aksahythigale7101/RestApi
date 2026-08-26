
from flask import jsonify, make_response

from Model.DbConnection import db


class USERMODEL():
    def GETFUNCTION(self):

        db.cursor.execute("SELECT * FROM parttime")
        results = db.cursor.fetchall()
        # for row in results:
        #     print(row)
        # return 'This is user info calling'

        if len(results) > 0:

            # res = make_response({"Employees": results}, 200)
            # res.headers['Access-Control-Allow-Origin'] = '*'
            # return res
            return make_response({"Employees": results}, 200)
            # return json.dumps(results)
        else:
            return make_response({"Message": "No Data In Database"}, 204)

    def user_addone_model(self, data):
        # print(data)
        # Iquery = (f"INSERT INTO parttime(EmpId,EmpName,DeptId,Salary,Age)VALUES"
        #              f"'{data['EmpId']}','{data['EmpName']}','{data['DeptId']}','{data['Salary']}"
        #              f",{data['Age']}'")
        # db.cursor.execute(Iquery)
        iquery = "INSERT INTO parttime (EmpId, EmpName, DeptId, Salary, Age) VALUES (%s, %s, %s, %s, %s)"
        db.cursor.execute(
            iquery,
            (
                data["EmpId"],
                data["EmpName"],
                data["DeptId"],
                data["Salary"],
                data["Age"],
            ),
        )
        db.connection.commit()
        return jsonify({"message": "Employee added successfully!"}), 201

    def user_update_model(self, data):
        iquery = "UPDATE parttime SET EmpName = %s, DeptId = %s, Salary = %s, Age = %s WHERE EmpId = %s"
        db.cursor.execute(
            iquery,
            (

                data["EmpName"],
                data["DeptId"],
                data["Salary"],
                data["Age"],
                data["EmpId"],  # Moved to the end to match the WHERE clause placeholder

            )
        )#pass all paramter otherwise pass single paramter
        db.connection.commit()
        if db.cursor.rowcount > 0:
            return jsonify({"message": "Employee added successfully!"}), 201
        else:
            return jsonify({"message": "Employee not added!"}), 201

    def user_delete_model(self, data,Uid):
        print(Uid)
        iquery = "DELETE FROM parttime WHERE EmpId = %s"
        #db.cursor.execute(iquery, (data,))
        db.cursor.execute(iquery, (Uid,))
        #db.cursor.execute(iquery,( data["EmpId"],) )
        db.connection.commit()
        return jsonify({"message": "PartTime Table Emmployee Recored Delete!"}), 201

    def user_patch_model(self, data,Uid):
        qry="Update parttime set "
       # print(data)
        for key in data:
            qry+=f"{key}={data[key]},"
        qry=qry[:-1]
        qry+=f" where EmpId={Uid}"

        db.cursor.execute(qry)
        #print(qry)

        db.connection.commit()
        if db.cursor.rowcount > 0:
            return jsonify({"message": "Employee added successfully!"}), 201
        else:
            return jsonify({"message": "Employee not added!"}), 201



    def user_filter_model(self , limit , page):
        limit=int(limit)
        page=int(page)
        start=(page*limit)-limit
        db.cursor.execute( f"SELECT * FROM parttime LIMIT {start}, {limit}")
        results = db.cursor.fetchall()

        if len(results) > 0:
         return make_response({"Employees": results}, 200)
        else:
            return make_response({"Message": "No Data In Database"}, 204)




