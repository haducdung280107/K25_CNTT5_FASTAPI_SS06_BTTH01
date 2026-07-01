from fastapi import FastAPI,HTTPException
from pydantic import BaseModel , Field
from typing import Optional
app=FastAPI()
courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]
class CoursesDxD(BaseModel):
    code:str =Field(...,min_length=1)
    name:str =Field(...,min_length=1)
    duration:int =Field(...,ge=0)
    fee:int =Field(...,gt=0)
@app.post("/courses")
def post_courses(courses_data :CoursesDxD):
    new_id=max([item["id"] for item in courses],default=0)+1
    new_courses={
        "id":new_id,
        "code":courses_data.code,
        "name":courses_data.name,
        "duration":courses_data.duration,
        "fee":courses_data.fee
    }
    courses.append(new_courses)
    return new_courses

@app.get("/courses")
def get_courses():
    return courses

@app.get("/courses/{course_id}")
def get_courses_id(course_id:int):
    for product in courses:
        if product["id"] == course_id:
            return product
        
    raise HTTPException(status_code=404, detail="Courses not found")

@app.put("/courses/{course_id}")
def put_courses(course_id:int,courses_data :CoursesDxD):
    flag=None
    for item in courses:
        if item["id"]==course_id:
            flag=item
        if item["code"]==courses_data.code and item["id"] != course_id:
            raise HTTPException(status_code=400, detail="Courses code already exists")
    if flag is None:
        raise HTTPException(status_code=404,detail="Courses not found")
    flag["code"]=courses_data.code
    flag["name"]=courses_data.name
    flag["duration"]=courses_data.duration
    flag["fee"]=courses_data.fee
    return flag

@app.delete("/courses/{course_id}")
def delete_courses(course_id:int):
    for item in courses:
        if item["id"]==course_id:
            courses.remove(item)
            return {"message":"Xoá thành công"}
    raise HTTPException(status_code=404,detail="Courses not found")

@app.get("/courses/search")
def search_courses(
    keyword: Optional[str] = None, 
    min_fee: Optional[int] = None, 
    max_fee: Optional[int] = None
):
    search=courses
    if keyword:
        keyword_lower = keyword.lower()
        search=[
            item for item in search
            if keyword_lower in item["name"].lower() or keyword_lower in item["code"].lower()
        ]
    if min_fee is not None:
        search= [item for item in search if item["fee"] >= min_fee]
    if max_fee is not None:
        search= [item for item in search if item["fee"] <= max_fee]
    return search