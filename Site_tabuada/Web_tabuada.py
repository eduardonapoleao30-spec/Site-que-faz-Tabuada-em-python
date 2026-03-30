import http.server
import socketserver
from urllib.parse import urlparse, parse_qs
import os

# Garante que o servidor usa a pasta onde está o script
os.chdir(os.path.dirname(__file__))

PORT = 8080

class Handler(http.server.SimpleHTTPRequestHandler):

    def do_GET(self):
        parsed = urlparse(self.path)
        caminho = parsed.path
        params = parse_qs(parsed.query)

        # Página inicial → serve index.html
        if caminho == "/":
            self.path = "index.html"
            return http.server.SimpleHTTPRequestHandler.do_GET(self)

        # Página da tabuada
        elif caminho == "/tabuada":
            if "num" not in params:
                return self.enviar_html("<h1>Erro: número não fornecido.</h1>")

            try:
                n = int(params["num"][0])
            except ValueError:
                return self.enviar_html("<h1>Erro: valor inválido.</h1>")

            linhas = ""
            for i in range(1, 11):
                linhas += f"{n} x {i} = {n*i}<br>"

            html = f"""
            <html>
            <head>
            <meta charset="UTF-8">
            <title>Tabuada de {n}</title>
            <style>
                body {{
                    font-family: Arial, sans-serif;
                    background: linear-gradient(135deg, #43e97b, #38f9d7);
                    margin: 0;
                    padding: 0;
                    display: flex;
                    height: 100vh;
                    align-items: center;
                    justify-content: center;
                }}

                .box {{
                    background: white;
                    padding: 25px;
                    width: 350px;
                    border-radius: 15px;
                    box-shadow: 0 5px 25px rgba(0,0,0,0.2);
                    text-align: center;
                    animation: fadeIn 0.6s ease-out;
                }}

                h1 {{
                    margin-bottom: 15px;
                }}

                .linha {{
                    padding: 5px 0;
                    font-size: 18px;
                }}

                a {{
                    display: inline-block;
                    margin-top: 15px;
                    text-decoration: none;
                    padding: 10px 20px;
                    background: #4facfe;
                    color: white;
                    border-radius: 10px;
                    transition: 0.2s;
                }}

                a:hover {{
                    background: #00c3ff;
                }}

                @keyframes fadeIn {{
                    from {{ opacity: 0; transform: translateY(20px); }}
                    to   {{ opacity: 1; transform: translateY(0); }}
                }}
            </style>
            </head>

            <body>
                <div class="box">
                    <h1>Tabuada do {n}</h1>
                    {''.join(f'<div class="linha">{linha}</div>' for linha in linhas.split("<br>") if linha)}
                    <a href="/">Voltar</a>
                </div>
            </body>
            </html>
            """
            return self.enviar_html(html)

        # Qualquer outra rota → 404
        else:
            self.send_error(404, "Página não encontrada")

    # Função para enviar HTML
    def enviar_html(self, conteudo):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(conteudo.encode("utf-8"))


# Iniciar servidor
with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"Servidor a correr em http://localhost:{PORT}")
    httpd.serve_forever()


