# ChatBot com IA

Um chatbot inteligente desenvolvido em Python usando Streamlit e OpenAI GPT-4o para criar uma interface de conversação interativa com segurança aprimorada através de variáveis de ambiente.

## 📋 Descrição

Este projeto implementa um chatbot com inteligência artificial que utiliza a API da OpenAI para gerar respostas conversacionais. A aplicação possui uma interface web simples e intuitiva construída com Streamlit, permitindo que os usuários conversem naturalmente com a IA. O projeto implementa boas práticas de segurança usando variáveis de ambiente para proteger informações sensíveis.

## 🚀 Funcionalidades

- Interface de chat em tempo real
- Integração com OpenAI GPT-4o
- Histórico de conversação mantido durante a sessão
- Interface web responsiva e fácil de usar
- Suporte a conversações contextuais
- **Configuração segura com variáveis de ambiente**

## 🛠️ Tecnologias Utilizadas

- **Python 3.12** - Linguagem de programação principal
- **Streamlit** - Framework para criação da interface web
- **OpenAI API** - Serviço de IA para geração de respostas
- **GPT-4o** - Modelo de linguagem utilizado
- **python-dotenv** - Gerenciamento de variáveis de ambiente

## 📦 Pré-requisitos

- Python 3.8 ou superior
- Conta na OpenAI com API key válida
- Git (para clonar o repositório)

## 🔧 Instalação

1. Clone o repositório:

```bash
git clone https://github.com/orlandocorreia2/python-chatbot_ia.git
cd python-chatbot_ia
```

1. Instale as dependências:

```bash
pip install streamlit openai python-dotenv
```

ou

```bash
pip install -r requirements.txt
```

2. Configure sua chave de API da OpenAI:
   - Crie uma conta em [openai.com](https://openai.com)
   - Gere sua chave de API
   - Copie o arquivo `.env.example` para `.env`:
   ```bash
   cp .env.example .env
   ```
   - Edite o arquivo `.env` e substitua pela sua chave de API:
   ```
   OPENAI_API_KEY="sua_chave_api_aqui"
   ```

## ▶️ Como Executar

1. Execute a aplicação:

```bash
streamlit run main.py
```

2. Acesse a aplicação no navegador (geralmente em `http://localhost:8501`)

3. Digite sua mensagem no campo de entrada e pressione Enter para conversar com a IA

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 🙏 Agradecimentos

- [OpenAI](https://openai.com) pela disponibilização da API
- [Streamlit](https://streamlit.io) pela excelente framework de desenvolvimento
- Comunidade Python pelas bibliotecas utilizadas
- [python-dotenv](https://github.com/theskumar/python-dotenv) pela gestão de variáveis de ambiente
