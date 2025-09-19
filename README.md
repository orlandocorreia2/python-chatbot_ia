# ChatBot com IA

Um chatbot inteligente desenvolvido em Python usando Streamlit e OpenAI GPT-4o para criar uma interface de conversação interativa.

## 📋 Descrição

Este projeto implementa um chatbot com inteligência artificial que utiliza a API da OpenAI para gerar respostas conversacionais. A aplicação possui uma interface web simples e intuitiva construída com Streamlit, permitindo que os usuários conversem naturalmente com a IA.

## 🚀 Funcionalidades

- Interface de chat em tempo real
- Integração com OpenAI GPT-4o
- Histórico de conversação mantido durante a sessão
- Interface web responsiva e fácil de usar
- Suporte a conversações contextuais

## 🛠️ Tecnologias Utilizadas

- **Python** - Linguagem de programação principal
- **Streamlit** - Framework para criação da interface web
- **OpenAI API** - Serviço de IA para geração de respostas
- **GPT-4o** - Modelo de linguagem utilizado

## 📦 Pré-requisitos

- Python 3.8 ou superior
- Conta na OpenAI com API key válida
- Pacotes Python necessários (veja instalação)

## 🔧 Instalação

1. Clone o repositório:

```bash
git clone https://github.com/orlandocorreia2/python-chatbot_ia.git
cd python-chatbot_ia
```

2. Instale as dependências:

```bash
pip install streamlit openai
```

3. Configure sua chave de API da OpenAI:
   - Crie uma conta em [openai.com](https://openai.com)
   - Gere sua chave de API
   - Substitua a chave no arquivo `main.py` (linha 6) pela sua chave pessoal

## ▶️ Como Executar

1. Execute a aplicação:

```bash
streamlit run main.py
```

2. Acesse a aplicação no navegador (geralmente em `http://localhost:8501`)

3. Digite sua mensagem no campo de entrada e pressione Enter para conversar com a IA

## 📁 Estrutura do Projeto

```
chatbot_ia/
├── main.py          # Arquivo principal da aplicação
└── README.md        # Documentação do projeto
```

## 🔒 Segurança

⚠️ **Importante**: Nunca compartilhe sua chave de API da OpenAI publicamente. Para uso em produção, considere:

- Usar variáveis de ambiente para armazenar a chave de API
- Implementar autenticação de usuários
- Configurar limites de uso da API

### Exemplo de uso com variável de ambiente:

```python
import os
from openai import OpenAI

api_key = os.getenv("OPENAI_API_KEY")
modelo = OpenAI(api_key=api_key)
```

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 🙏 Agradecimentos

- OpenAI pela disponibilização da API
- Streamlit pela excelente framework de desenvolvimento
- Comunidade Python pelas bibliotecas utilizadas
