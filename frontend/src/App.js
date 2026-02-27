import React, { useEffect, useState } from "react";

function App() {
  const [message, setMessage] = useState("");

useEffect(() => {
  fetch("http://127.0.0.1:8000/")  // ou http://localhost:8000/
    .then(res => res.json())
    .then(data => setMessage(data.message))
    .catch(err => console.error("Erreur fetch:", err));
}, []);

  return (
    <div>
      <h1>Gestion Association</h1>
      <p>{message}</p>
    </div>
  );
}

export default App;