# Automação de envio de e-mails com Python
Projeto desenvolvido em Python utilizando `PyAutoGUI` para automatizar o processo de envio de e-mails pelo navegador.

O objetivo é reduzir tarefas repetitivas simulando ações do usuário, como abrir o navegador, acessar o serviço de e-mail, preencher destinatário, assunto, corpo da mensagem e anexar arquivos.

Durante o desenvolvimento também foram aplicados conceitos de automação de interface gráfica, organização de projetos, versionamento com Git e gerenciamento de dependências utilizando ambientes virtuais.

---

## Funcionalidades 
- Abrir o navegador automaticamente 
- Acessar o e-mail já autenticado
- Criar uma nova mensagem 
- Preencher destinatário
- Preencher assunto
- Escrever o corpo do e-mail
- Anexar um arquivo
- Enviar mensagem 

---

## Tecnologias utilizadas 
- Python
- `PyAutoGUI`
- `Pyperclip`
- `time`
- `OpenCV`

---

## Ferramentas 
- Git
- GitHub
- Visual Studio Code

---

## Melhorias implementadas 
Inicialmente o projeto utilizava coordenadas fixas da tela.
Posteriormente foi refatorado para utilizar `locateOnScreen()` toornando a automação mais flexível e menos dependente da posição do mouse.

---

## Estrutura do projeto

```
AutomacaoEmail/
│
├── imagens/
│   └── botao_escrever.png
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Como executar 

1. Clone este repositório 
``` bash
git clone https://github.com/apauladev/automacao-email-python.git
```

2. Crie um ambiente virtual
```bash
python -m venv .venv
```

3. Ative o ambiente virtual
Windows
```bash
.venv\Scripts\activate
```

4. Instale as dependências 
```bash
pip install -r requirements.txt
```

5. Execute
```bash
python main.py
```

---

## Observações 

O projeto utiliza automação de interface gráfica.
É necessário:
- possuir um navegador instalado;
- manter a conta do e-mail previamente autenticada;
- utilizar uma resolução de tela compatível;
- garantir que a imagem utilizada pelo locateOnScreen esteja visível.

---

## Aprendizados

Durante o desenvolvimento deste projeto foram praticados:
- Automação de interface gráfica com Python;
- Utilização do locateOnScreen() para localizar elementos na tela;
- Criação de ambientes virtuais (venv);
- Gerenciamento de dependências com requirements.txt;
- Versionamento de código utilizando Git;
- Publicação de projetos no GitHub.

---

## Autora
 
**Ana Paula**

Estudante de Ciência da Computação

Interesses:
- Engenharia de Software;
- Automação;
- Cibersegurança.


