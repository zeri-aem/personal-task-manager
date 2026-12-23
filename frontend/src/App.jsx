// import { useState } from "react";
// import heroImg from './assets/hero.png'
// import reactLogo from './assets/react.svg'
// import viteLogo from './assets/vite.svg'
import Title from "./components/Title";
import "./App.css";
import TaskCreator from "./components/TaskCreator";
import TaskList from "./components/TaskList";

function App() {
  // const [count, setCount] = useState(0)

  return (
    <main>
      <Title />
      <TaskCreator />
      <TaskList />
    </main>
  );
}

export default App;
