import vertexai
from vertexai.generative_models import GenerativeModel

vertexai.init(project="regulare-ia-nova", location="us-central1")

modelo = GenerativeModel("gemini-2.0-flash-001")

resposta = modelo.generate_content(
    "Teste de autenticação: confirme integração segura com Regulare AI e Gemini Pro."
)

print("✅ Conexão estabelecida com sucesso!")
print("Gemini respondeu:\n", resposta.text)
