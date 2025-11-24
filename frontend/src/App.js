import Form from "./components/Form";

function App() {
  const sendData = async (data) => {
    try {
      // 👇 Ahora llamamos a la API de FastAPI, NO al front
      const res = await fetch("http://127.0.0.1:8000/clientes", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          nombre: data.nombre,
          email: data.email,
          telefono: data.telefono,
          acepto_politica: data.acepto_politica,
          origen: data.origen || "web",
        }),
      });

      if (!res.ok) {
        const errorText = await res.text();
        console.error("Error API:", res.status, errorText);
        alert("Hubo un error enviando los datos:\n" + errorText);
        return;
      }

      const response = await res.json();
      console.log("Datos enviados:", response);

      // 👇 Mostrar el código de descuento que devuelve la API
      alert(
        `Cliente creado correctamente.\nCódigo de descuento: ${response.codigo_descuento}`
      );
    } catch (error) {
      console.error("Error al enviar:", error);
      alert("No se pudo conectar con la API");
    }
  };

  const openTable = () => {
    // Mejor enviarte a la documentación de la API (o más adelante a un dashboard)
    window.location.href = "http://127.0.0.1:8000/docs";
  };

  return (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        gap: "20px",
        alignItems: "center",
        marginTop: "40px",
      }}
    >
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
