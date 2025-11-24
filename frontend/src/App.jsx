import { useState } from 'react'
import './App.css'

function App() {
  const [formData, setFormData] = useState({
    Brand: 'Dell',
    Processor: 'i5',
    RAM_GB: 8,
    Storage_GB: 512,
    GPU: 'RTX 3050'
  })
  const [price, setPrice] = useState(null)
  const [loading, setLoading] = useState(false)

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    })
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setLoading(true)
    setPrice(null)

    // Convert string inputs to numbers where necessary
    const payload = {
      ...formData,
      RAM_GB: parseInt(formData.RAM_GB),
      Storage_GB: parseInt(formData.Storage_GB)
    }

    try {
      // In Phase 3, we will change this URL to your Render URL.
      // For now, it points to your local Python backend.
      // Use the environment variable if available, otherwise use localhost
        const API_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000';

        const response = await fetch(`${API_URL}/predict`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(payload),
      })

      const data = await response.json()
      if (data.estimated_price) {
        setPrice(data.estimated_price)
      } else {
        alert("Error predicting price")
      }
    } catch (error) {
      console.error("Error:", error)
      alert("Failed to connect to backend. Is it running?")
    }
    setLoading(false)
  }

  return (
    <div className="container">
      <h1>💻 Laptop Price Predictor</h1>
      
      <form onSubmit={handleSubmit}>
        <div className="form-group">
          <label>Brand</label>
          <select name="Brand" value={formData.Brand} onChange={handleChange}>
            <option value="Dell">Dell</option>
            <option value="HP">HP</option>
            <option value="Lenovo">Lenovo</option>
            <option value="Asus">Asus</option>
            <option value="Apple">Apple</option>
            <option value="MSI">MSI</option>
          </select>
        </div>

        <div className="form-group">
          <label>Processor</label>
          <select name="Processor" value={formData.Processor} onChange={handleChange}>
            <option value="i3">Intel i3 / Ryzen 3</option>
            <option value="i5">Intel i5 / Ryzen 5</option>
            <option value="i7">Intel i7 / Ryzen 7</option>
            <option value="i9">Intel i9</option>
            <option value="M1">Apple M1</option>
            <option value="M2">Apple M2</option>
          </select>
        </div>

        <div className="form-group">
          <label>RAM (GB)</label>
          <select name="RAM_GB" value={formData.RAM_GB} onChange={handleChange}>
            <option value="4">4 GB</option>
            <option value="8">8 GB</option>
            <option value="16">16 GB</option>
            <option value="32">32 GB</option>
            <option value="64">64 GB</option>
          </select>
        </div>

        <div className="form-group">
          <label>Storage (GB)</label>
          <select name="Storage_GB" value={formData.Storage_GB} onChange={handleChange}>
            <option value="256">256 GB</option>
            <option value="512">512 GB</option>
            <option value="1024">1 TB</option>
            <option value="2048">2 TB</option>
          </select>
        </div>

        <div className="form-group">
          <label>GPU</label>
          <select name="GPU" value={formData.GPU} onChange={handleChange}>
            <option value="None">None (Integrated)</option>
            <option value="GTX 1650">GTX 1650</option>
            <option value="RTX 3050">RTX 3050</option>
            <option value="RTX 3060">RTX 3060</option>
            <option value="RTX 4060">RTX 4060</option>
            <option value="RTX 4090">RTX 4090</option>
          </select>
        </div>

        <button type="submit" disabled={loading}>
          {loading ? 'Thinking...' : 'Predict Price'}
        </button>
      </form>

      {price && (
        <div className="result">
          <h2>Estimated Price:</h2>
          <p className="price-tag">₹ {price.toLocaleString()}</p>
        </div>
      )}
    </div>
  )
}

export default App