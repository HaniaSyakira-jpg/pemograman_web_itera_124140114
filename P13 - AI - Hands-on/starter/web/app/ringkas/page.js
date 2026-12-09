
"use client";

import { useState } from "react";

export default function RingkasPage() {
  const [sinopsis, setSinopsis] = useState("");
  const [hasil, setHasil] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [controller, setController] = useState(null);

  async function prosesAI(e) {
    e.preventDefault();

    if (sinopsis.trim().length < 50) {
      setError("Sinopsis minimal 50 karakter.");
      return;
    }

    const abortController = new AbortController();
    setController(abortController);
    setLoading(true);
    setError("");
    setHasil("");

    try {
      const response = await fetch(
        "http://127.0.0.1:8000/rekomendasi-kategori",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({ sinopsis }),
          signal: abortController.signal,
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Gagal memproses sinopsis.");
      }

      setHasil(
        `Kategori: ${data.kategori}\nAlasan: ${data.alasan}`
      );
    } catch (err) {
      if (err.name === "AbortError") {
        setError("Permintaan berhasil dibatalkan.");
      } else {
        setError(err.message || "Tidak dapat terhubung ke server.");
      }
    } finally {
      setLoading(false);
      setController(null);
    }
  }

  function batalkan() {
    if (controller) {
      controller.abort();
    }
  }

  return (
    <main style={{
      maxWidth: "750px",
      margin: "50px auto",
      padding: "25px",
      fontFamily: "Arial, sans-serif"
    }}>
      <h1>Rekomendasi Kategori Film dan Serial</h1>

      <p>
        Masukkan sinopsis film atau serial untuk mendapatkan
        rekomendasi kategori menggunakan AI.
      </p>

      <form onSubmit={prosesAI}>
        <label htmlFor="sinopsis">
          <strong>Sinopsis Film atau Serial</strong>
        </label>

        <textarea
          id="sinopsis"
          value={sinopsis}
          onChange={(e) => setSinopsis(e.target.value)}
          placeholder="Masukkan sinopsis minimal 50 karakter..."
          rows={7}
          required
          style={{
            width: "100%",
            padding: "12px",
            marginTop: "10px",
            boxSizing: "border-box"
          }}
        />

        <p>{sinopsis.length} / 4000 karakter</p>

        <button type="submit" disabled={loading}>
          {loading ? "Memproses..." : "Rekomendasikan Kategori"}
        </button>

        {loading && (
          <button
            type="button"
            onClick={batalkan}
            style={{ marginLeft: "10px" }}
          >
            Batal
          </button>
        )}
      </form>

      {loading && <p>AI sedang menganalisis sinopsis...</p>}

      {error && (
        <p style={{ color: "red" }}>{error}</p>
      )}

      {hasil && (
        <section style={{ marginTop: "25px" }}>
          <h2>Hasil Rekomendasi</h2>
          <p><strong>Dibuat AI</strong></p>

          <textarea
            value={hasil}
            onChange={(e) => setHasil(e.target.value)}
            rows={5}
            style={{
              width: "100%",
              padding: "12px",
              boxSizing: "border-box"
            }}
          />

          <p>Hasil dapat diedit sebelum digunakan.</p>
        </section>
      )}
    </main>
  );
}
