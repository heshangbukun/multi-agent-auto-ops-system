import axios from 'axios'

export const runTask = (taskName) => {
  return axios.post(`http://127.0.0.1:8000/api/run-task?task_name=${taskName}`)
}
