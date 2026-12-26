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
    <main className="flex flex-col items-center pt-12 min-h-screen">
      <div className="flex flex-col w-full max-w-2xl gap-6">
        <Title />
        <TaskCreator />
        <TaskList />
      </div>
    </main>
  );
}

export default App;
