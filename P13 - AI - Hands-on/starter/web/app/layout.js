export const metadata = {
  title: "API Ringkas",
  description: "Aplikasi ringkasan pengumuman",
};

export default function RootLayout({ children }) {
  return (
    <html lang="id">
      <body>{children}</body>
    </html>
  );
}