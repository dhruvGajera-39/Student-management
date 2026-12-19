import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
import psycopg2
import os
load_dotenv()
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],       # Use ["*"] to allow all origins (for local testing only)
    allow_credentials=False,      # Allow cookies and authorization headers
    allow_methods=["*"],         # Allow all HTTP methods (GET, POST, PUT, DELETE, etc.)
    allow_headers=["*"],         # Allow all headers
)

         # Creating an object
# connection = psycopg2.connect(
#     host=os.getenv('DB_HOST', 'localhost'),
#     port=os.getenv('DB_PORT', '5432'),
#     database=os.getenv('DB_NAME', 'postgres'),
#     user=os.getenv('DB_USER', 'postgres'),
#     password=os.getenv('DB_PASSWORD', '')
#
connection = psycopg2.connect(os.getenv('DATABASE_URL'))

class student(BaseModel):
    id : int 
    name : str
    course : str

@app.get('/students')  # Get all students
def get_all_students():
    cursor = connection.cursor()        # It execute the query
    cursor.execute('SELECT * FROM students')
    rows = cursor.fetchall()

    result = []
    for row in rows:
        result.append({
            'id': row[0],
            'name': row[1],
            'course': row[2]
        })
    cursor.close()
    return result

@app.get('/students/{id}') # Get Single Student
def get_single_student(id: int):
    try:
        cursor = connection.cursor()
        cursor.execute('SELECT * FROM students WHERE id=%s', (id,))
        row = cursor.fetchone()
        cursor.close()
        return {
            'id': row[0],
            'name': row[1],
            'course': row[2]
        }
    except:
        raise HTTPException(status_code=404,detail='ID not found')
 
#create student record
@app.post('/students')
def create_student_record(student: student):
    try:
        cursor = connection.cursor()
        cursor.execute('INSERT INTO students (id, name, course) VALUES (%s, %s, %s)', (student.id, student.name, student.course))
        connection.commit()
        cursor.close()
        return {'detail': 'Student added successfully'}
    except psycopg2.IntegrityError:
        connection.rollback()
        raise HTTPException(status_code=400, detail='Student with this ID already exists')
    except Exception as e:
        connection.rollback()
        cursor.close()
        raise HTTPException(status_code=500, detail=f'Unable to create student: {e}')

#update student record
@app.put('/students/{id}')
def update_student_record(id: int, student: student):
    cursor = connection.cursor()
    cursor.execute('UPDATE students SET name=%s, course=%s WHERE id=%s', (student.name, student.course, id))
    connection.commit()
    cursor.close()
    return {'detail': 'Student updated successfully'}

#partial update student record
@app.patch('/students/{id}')
def partial_update_student_record(id: int, student: student):
    cursor = connection.cursor()
    if(student.name != None):
        cursor.execute('UPDATE students SET name=%s WHERE id=%s', (student.name, id))
    if(student.course != None):
        cursor.execute('UPDATE students SET course=%s WHERE id=%s', (student.course, id))
    if(student.id != None):
        cursor.execute('UPDATE students SET id=%s WHERE id=%s', (student.id, id))
    if cursor.rowcount == 0:
        cursor.close()
        raise HTTPException(status_code=404, detail='Student not found')
    connection.commit()
    cursor.close()
    return HTTPException(status_code=200, detail='Student updated successfully')

#delete student record
@app.delete('/students/{id}')
async def delete_student_record(id: int):
    cursor = connection.cursor()
    cursor.execute('DELETE FROM students WHERE id=%s', (id,))
    if cursor.rowcount == 0:
        cursor.close()
        raise HTTPException(status_code=404, detail='Student not found')
    connection.commit()
    cursor.close()
    return {'detail': 'Student deleted successfully'}
