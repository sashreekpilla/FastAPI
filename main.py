# py -m pip install fastapi pydantic uvicorn

#to run app on browser and automatically update.
#py -m uvicorn main:app --reload


from fastapi import FastAPI, HTTPException, Path, Query
import json

app=FastAPI()

#localhost:8000/hello
@app.get("/hello")
def say_hello():
    return "Hello everyone!"

#localhost:8000/bye
@app.get("/bye")
def say_bye():
    return "bye everyone!"


#load students data from students.json file
def load_students_data():
    with open('students.json','r') as f:
        students_data = json.load(f)

    return students_data


@app.get("/students")
def get_all_students():
    #return students from students.json file
    return load_students_data()


#path parameter
#three dots means the input is mandatory
@app.get("/students/{student_id}")
def get_student_with_id(student_id: str=Path(...,description="Student id which you want to access")):
    data=load_students_data()

    if student_id not in data:
        raise HTTPException(status_code=404,detail="Detail with given id not found")
    
    return data[student_id]


#Query parameter
#/students?student_id=ST001
@app.get("/studentss")
def get_student_with_id(student_id: str=Query(...,description="Student id which you want to access")):
    data=load_students_data()

    if student_id not in data:
        raise HTTPException(status_code=404,detail="Detail with given id not found")
    
    return data[student_id]