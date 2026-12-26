import axios from "axios";
import { useEffect, useState } from "react";
import { SquarePen, Trash, CircleCheck } from "lucide-react";

const TaskList = () => {
  const [tasks, setTasks] = useState([]);
  const [editingTaskId, setEditingTaskId] = useState(null);
  const [editedTask, setEditedTask] = useState({
    title: "",
    description: "",
  });

  // Initialize tasks from the database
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

  const handleEdit = (task) => {
    setEditingTaskId(task.id);

    setEditedTask((prev) => ({
      ...prev,
      title: task.title,
      description: task.description,
    }));
  };

  const handleChange = (event) => {
    // if (event.target.name == "title") {
    //   setEditedTask((prev) => ({
    //     ...prev,
    //     title: editedTask.title
    //   }))
    // } else if (event.target.name == "description") {
    //   setEditedTask((prev) => ({
    //     ...prev,
    //     description: editedTask.description
    //   }))
    // }

    const { name, value } = event.target;

    setEditedTask((prev) => ({
      ...prev,
      [name]: value,
    }));
  };

  const handleSave = async (task) => {
    try {
      const response = await axios.patch(
        `http://127.0.0.1:8000/tasks/${task.id}`,
        editedTask,
      );

      console.log("Task updated successfully");
      console.log(response.data);
      console.log(response.status);

      setTasks((prev) =>
        prev.map((taskList) =>
          taskList.id === response.data.id ? response.data : taskList,
        ),
      );

      setEditingTaskId(null);
    } catch (error) {
      console.error("Failed to update task:", error);
    }
  };

  return (
    <div className="flex flex-col gap-3">
      {tasks.map((task) => (
        <div
          key={task.id}
          className="flex flex-row justify-center border-b border-gray-300"
        >
          {editingTaskId === task.id ? (
            <>
              <input
                type="text"
                name="title"
                onChange={handleChange}
                value={editedTask.title}
                className="flex-1 min-w-0 w-full"
              />
              <input
                type="text"
                name="description"
                onChange={handleChange}
                value={editedTask.description}
                className="flex-5 min-w-0 w-full"
              />
              <button
                className="hover:cursor-pointer"
                type="button"
                onClick={() => handleSave(task)}
              >
                <CircleCheck size={20} className="hover:text-green-500" />
              </button>
            </>
          ) : (
            <>
              <div className="flex flex-1">{task.title}</div>
              <div className="flex flex-5">{task.description}</div>

              <div className="flex gap-2">
                <button
                  className="hover:cursor-pointer"
                  type="button"
                  onClick={() => handleEdit(task)}
                >
                  <SquarePen size={20} className="hover:text-orange-500" />
                </button>
                <button className="hover:cursor-pointer" onClick={() => {}}>
                  <Trash size={20} className="hover:text-red-500" />
                </button>
              </div>
            </>
          )}
        </div>
      ))}
    </div>
  );
};

//   const handleEdit = (task) => {
//     // const response = await axios(`http://127.0.0.1:8000/tasks/${task_id}`);

//     setEditingTaskId(task.id);

//     setEditedTask({
//       title: task.title,
//       description: task.description || "",
//     });
//   };

//   const handleChange = (event) => {
//     const { name, value } = event.target;

//     setEditedTask((prev) => ({
//       ...prev,
//       [name]: value,
//     }));
//   };

//   const handleDelete = (task) => {
//     setEditing(false);
//   };

//   return (
//     <div className="flex flex-col gap-3">
//       {tasks.map((task) => (
//         <div
//           key={task.id}
//           className="flex flex-row justify-center border-b border-gray-300"
//         >
//           {editingTaskId === task.id ? (
//             <>
//               <div className="flex flex-1 ">{task.title}</div>
//               <div className="flex flex-5 ">{task.description}</div>

//               <div className="flex gap-2">
//                 <button
//                   className="hover:cursor-pointer"
//                   type="button"
//                   onClick={() => handleEdit(task.id)}
//                 >
//                   <SquarePen size={20} className="hover:text-orange-500" />
//                 </button>
//                 <button
//                   className="hover:cursor-pointer"
//                   onClick={() => handleDelete(task.id)}
//                 >
//                   <Trash size={20} className="hover:text-red-500" />
//                 </button>
//               </div>
//             </>
//           ) : (
//             <>
//               <input
//                 type="text"
//                 name="title"
//                 onChange={handleChange}
//                 value={editedTask.title}
//                 className="flex flex-1 "
//               />
//               <input
//                 type="text"
//                 onChange={handleChange}
//                 value={editedTask.description}
//                 className="flex flex-5 "
//               />
//               <div className="flex gap-2">
//                 <button
//                   className="hover:cursor-pointer"
//                   type="button"
//                   onClick={() => handleEdit(task.id)}
//                 >
//                   <CircleCheck size={20} className="hover:text-green-500" />
//                 </button>
//               </div>
//             </>
//           )}
//         </div>
//       ))}
//     </div>
//   );
// };

export default TaskList;
