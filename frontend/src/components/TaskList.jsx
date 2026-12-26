import axios from "axios";
import { useEffect, useState } from "react";
import { SquarePen, Trash } from "lucide-react";

const TaskList = () => {
  const [tasks, setTasks] = useState([]);

  useEffect(() => {
    const fetchTasks = async () => {
      try {
        const response = await axios.get("http://127.0.0.1:8000/tasks");

        setTasks(response.data);

        console.log(response.data);
        console.log(response.error);
      } catch (error) {
        console.error(error);
      }
    };

    fetchTasks();
  }, []);

  const handleEdit = (task_id) => {
    console.log(task_id);
  };

  const handleDelete = (task_id) => {
    console.log(task_id);
  };

  return (
    <div className="flex flex-col gap-3">
      {tasks.map((task) => (
        <div
          key={task.id}
          className="flex flex-row justify-center border-b border-gray-300"
        >
          <div className="flex flex-1 ">{task.title}</div>
          <div className="flex flex-5 ">{task.description}</div>
          <div className="flex gap-2">
            <button
              className="hover:cursor-pointer"
              type="button"
              onClick={() => handleEdit(task.id)}
            >
              <SquarePen size={20} className="hover:text-orange-500" />
            </button>
            <button
              className="hover:cursor-pointer"
              onClick={() => handleDelete(task.id)}
            >
              <Trash size={20} className="hover:text-red-500" />
            </button>
          </div>
        </div>
      ))}
    </div>
  );
};

export default TaskList;
