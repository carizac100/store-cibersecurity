import { useState, useEffect } from "react";
import "../styles/form.styles.css";

export default function Form({ onSubmit }) {
  const [formData, setFormData] = useState({
    id: "",
    nombre: "",
    email: "",
    telefono: "",
    acepto_politica: false,
    origen: "web",
    fecha_registro: new Date().toISOString(),
  });

  useEffect(() => {
    // Mantener fecha_registro actualizada al abrir el formulario
    setFormData((f) => ({ ...f, fecha_registro: new Date().toISOString() }));
  }, []);

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    const newValue = type === "checkbox" ? checked : value;

    setFormData({
      ...formData,
      [name]: newValue,
    });

    // 🚨 Cuando aceptan la política, mostramos el mensaje de privacidad
    if (name === "acepto_politica" && checked) {
      alert(
        "Política de Privacidad – resumen\n\n" +
          "• Los datos que registras (nombre, correo, teléfono y origen) se usan únicamente para:\n" +
          "  - crear tu registro como cliente,\n" +
          "  - generar y administrar tus códigos de descuento,\n" +
          "  - mejorar los servicios de la tienda.\n\n" +
          "• No compartimos tus datos con terceros ajenos a la tienda sin tu autorización.\n" +
          "• Tus datos se almacenan en una base de datos protegida y solo el personal autorizado puede acceder a ellos.\n" +
          "• Puedes solicitar la actualización o eliminación de tu información escribiendo a nuestro correo de contacto.\n" +
          "• No pedimos contraseñas ni datos bancarios en este formulario."
      );
    }
  };

  const handleSubmit = (e) => {
    e.preventDefault();

    // Si NO aceptó la política, no dejamos enviar
    if (!formData.acepto_politica) {
      alert("Debes aceptar la política de privacidad para continuar.");
      return;
    }

    // Normalizar datos: no enviar id vacío
    const payload = { ...formData };
    if (!payload.id) delete payload.id;
    if (!payload.fecha_registro) delete payload.fecha_registro;

    onSubmit(payload);
  };

  return (
    <form className="form-container" onSubmit={handleSubmit}>
      <h2 className="form-title">Registro de Cliente</h2>

      <label className="form-label">ID</label>
      <input
        type="text"
        name="id"
        value={formData.id}
        onChange={handleChange}
        className="form-input"
        placeholder="CC NIT o pasaporte"
        required
      />

      <label className="form-label">Nombre</label>
      <input
        type="text"
        name="nombre"
        value={formData.nombre}
        onChange={handleChange}
        className="form-input"
        required
      />

      <label className="form-label">Email</label>
      <input
        type="email"
        name="email"
        value={formData.email}
        onChange={handleChange}
        className="form-input"
        required
      />

      <label className="form-label">Teléfono</label>
      <input
        type="text"
        name="telefono"
        value={formData.telefono}
        onChange={handleChange}
        className="form-input"
      />

      <label className="form-label">Origen</label>
      <select
        name="origen"
        value={formData.origen}
        onChange={handleChange}
        className="form-input"
      >
        <option value="web">Web</option>
        <option value="app">App</option>
        <option value="campaña">Campaña</option>
      </select>

      <label className="form-label">Fecha de registro</label>
      <input
        type="datetime-local"
        name="fecha_registro"
        value={new Date(formData.fecha_registro).toISOString().slice(0, 16)}
        onChange={(e) => {
          // convertir datetime-local (YYYY-MM-DDTHH:mm) a ISO
          const iso = new Date(e.target.value).toISOString();
          handleChange({ target: { name: "fecha_registro", value: iso, type: "text" } });
        }}
        className="form-input"
      />

      <div className="form-checkbox">
        <input
          type="checkbox"
          name="acepto_politica"
          checked={formData.acepto_politica}
          onChange={handleChange}
        />
        <span>Acepto la política de privacidad</span>
      </div>

      <button type="submit" className="form-button-submit">
        Enviar Datos
      </button>
    </form>
  );
}
