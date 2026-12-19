import { useEffect, useState } from 'react'
import './App.css'
import axios from 'axios'


function App() {
  const [students, setStudents] = useState([])         //age = 0
  //age = 24
  const [id, setID] = useState('')
  const [name, setName] = useState('')
  const [course, setCourse] = useState('')
  const [isEdit, setIsEdit] = useState(false)
  const [editID, setEditID] = useState('')
  const BASE_URL = import.meta.env.VITE_API_URL || 'https://student-management-cdf9.onrender.com'
  
  async function fetchAllStudents() {
    const responce = await axios.get(`${BASE_URL}/students`)          // print result 2 times
    const result = responce.data
    setStudents(result)                     // print result 2 times
  }

  // useEffect(function, array)
  useEffect(() => {
    fetchAllStudents()
  }, [])

  // function saveID
  function saveID(event) {
    setID(event.target.value)
  }
  function saveName(event) {
    setName(event.target.value)
  }
  function saveCourse(event) {
    setCourse(event.target.value)
  }

  async function submitForm(event) {
    event.preventDefault()

    try {
      const student = { id: Number(id), name, course }
      const response = isEdit
        ? await axios.put(`${BASE_URL}/students/${editID}`, student)
        : await axios.post(`${BASE_URL}/students`, student)
      window.alert(response.data.detail)
      setIsEdit(false)
      setEditID('')
      setID('')
      setName('')
      setCourse('')
      await fetchAllStudents()
    } catch (error) {
      window.alert(error.response?.data?.detail ?? 'Unable to save the student.')
    }
  }

  function editData(s) {
    setEditID(s.id)
    setID(String(s.id))
    setName(s.name)
    setCourse(s.course)
    setIsEdit(true)
  }



  async function deleteData(id) {
    const response = await axios.delete(`${BASE_URL}/students/${id}`)
    window.alert(response.data.detail)
    fetchAllStudents()
  }

  return (
    <div className='container'>
      <h1>Student Management System</h1>
      <form className='student-form' onSubmit={submitForm}>
        <input type="number" placeholder='ID' value={id} onChange={saveID} required />
        <input type="text" placeholder='Name' value={name} onChange={saveName} required />
        <input type="text" placeholder='Course' value={course} onChange={saveCourse} required />
        <button type="submit">{isEdit ? 'Update' : 'Submit'}</button>
      </form>
      <table>
        <thead>
          <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Course</th>
            <th>Edit</th>
            <th>Delete</th>
          </tr>
        </thead>
        <tbody>
          {students.map((s) => {
            return (
              <tr key={s.id}>
                <td>{s.id}</td>
                <td>{s.name}</td>
                <td>{s.course}</td>
                <td><button type="button" className='edit-btn' onClick={() => editData(s)}>Edit</button></td>
                <td><button type="button" className='delete-btn' onClick={() => deleteData(s.id)}>Delete</button></td>
              </tr>
            )
          })}
        </tbody>
      </table>
    </div>
  )
}


export default App
