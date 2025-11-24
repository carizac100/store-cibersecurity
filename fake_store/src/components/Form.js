import { useState, useEffect } from "react";
import "../styles/form.styles.css"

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
    setFormData({
      ...formData,
      [name]: type === "checkbox" ? checked : value,
    });
  };

  const handleSubmit = (e) => {
    e.preventDefault();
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
          handleChange({ target: { name: "fecha_registro", value: iso } });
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