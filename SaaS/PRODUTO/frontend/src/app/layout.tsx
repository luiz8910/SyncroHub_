import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "SyncroHUB — Produto",
  description: "Validação operacional de cadastro de produtos TOTVS Moda",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="pt-BR">
      <body className="bg-gray-100 text-gray-900 antialiased">
        <header className="bg-white border-b border-gray-200 px-6 py-3 flex items-center gap-3">
          <span className="text-lg font-bold text-gray-800">SyncroHUB</span>
          <span className="text-gray-300">|</span>
          <span className="text-sm font-medium text-blue-600">Módulo Produto</span>
        </header>
        <main className="max-w-7xl mx-auto px-4 py-6">{children}</main>
      </body>
    </html>
  );
}
