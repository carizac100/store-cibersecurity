import Form from "./components/Form";

function App() {
  const sendData = async (data) => {
    try {
      const res = await fetch("http://localhost:3000/clientes", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data),
      });
      const response = await res.json();
      console.log("Datos enviados:", response);
      alert("Datos enviados correctamente");
    } catch (error) {
      console.error("Error al enviar:", error);
      alert("Hubo un error enviando los datos");
    }
  };

  const openTable = () => {
    window.location.href = "http://localhost:3000/clientes";
  };

  return (
    <div style={{ display: "flex", flexDirection: "column", gap: "20px", alignItems: "center", marginTop: "40px" }}>
      <Form onSubmit={sendData} />

      <button
        onClick={openTable}
        style={{
          padding: "12px 16px",
          background: "#111827",
          color: "white",
          border: "none",
          borderRadius: "10px",
          cursor: "pointer",
        }}
      >
        Revisar Tabla de Datos
      </button>
    </div>
  );
}

export default App;
