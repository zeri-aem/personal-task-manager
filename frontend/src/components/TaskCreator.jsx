import { useState } from "react";
import { Plus } from "lucide-react";
import axios from "axios";

const TaskCreator = () => {
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");

  const handleSubmit = async (event) => {
    event.preventDefault();

    const payload = {
      title,
      description,
    };

    // Axios
    try {
      const response = await axios.post("http://127.0.0.1:8000/tasks", payload);

      console.log(response.data);
    } catch (error) {
      console.error(error);
    } finally {
      setTitle("");
      setDescription("");
    }
  };

  return (
    <>
      <h1>Task Creator</h1>
      <form onSubmit={handleSubmit}>
        <div className="flex flex-row gap-5 bg-amber-800">
          <input
            type="text"
            className="rounded"
            value={title}
            onChange={(event) => setTitle(event.target.value)}
          />
          <input
            type="text"
            className="rounded"
            value={description}
            onChange={(event) => setDescription(event.target.value)}
          />
          <button type="submit" className="rounded">
            <Plus size={20} />
          </button>
        </div>
      </form>
    </>
  );
};

export default TaskCreator;
