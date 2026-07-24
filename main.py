import pyautogui
import time
import pyperclip

TEMPO_CARREGAMENTO = 1
time.sleep(TEMPO_CARREGAMENTO)

# Projeto desenvolvido em Windows (caso execute em outro sistema substitua a seguinte tecla)
pyautogui.press("win")

# Navegador utilizado foi edge, se preferir pode substituir
NAVEGADOR = "edge"
pyautogui.write(NAVEGADOR)
pyautogui.press("enter")
TEMPO_CARREGAMENTO = 3
time.sleep(TEMPO_CARREGAMENTO)

# OBSERVAÇÃO IMPORTANTE: o email precisa já estar logado no navegador escolhido, caso contrário o código não funcionará. 
# Acessando o site do Gmail, caso utilize outro serviço de email, substitua o link abaixo.
# É importante copiar o link do email logado no navegador e não o link para realizar login ainda. Obs: o link a seguir é apenas exemplo.
LINK_EMAIL_LOGADO = "https://mail.google.com/mail/u/0/#inbox"
pyautogui.write(LINK_EMAIL_LOGADO)
pyautogui.press("enter")
TEMPO_CARREGAMENTO = 5
time.sleep(TEMPO_CARREGAMENTO)
# A seguinte linha corresponde à função de clicar no botão de ESCREVER. Está substituindo o comando de clicar numa posição específica (pyautogui click) que muda de acordo com as telas.
BOTAO_ESCREVER = pyautogui.locateOnScreen("imagens/botao_escrever.png", confidence=0.8)
if BOTAO_ESCREVER: 
    x,y = pyautogui.center(BOTAO_ESCREVER)
    pyautogui.click(x,y)
else:
    print("Botão não encontrado na tela. Certifique-se de que a imagem 'botao_escrever.png' está correta e visível na tela.")

# Criei uma variável para armazenar o email do destinatário (email hipotético, portanto será necessário substituir pelo email desejado)
DESTINATARIO_EMAIL = "destinatario@exemplo.com"
pyautogui.write(DESTINATARIO_EMAIL)
TEMPO_CARREGAMENTO = 5
time.sleep(TEMPO_CARREGAMENTO)
pyautogui.press("tab")
pyautogui.press("tab")
TEMPO_CARREGAMENTO = 4
time.sleep(TEMPO_CARREGAMENTO)

# A linha seguinte corresponde ao assunto do email, caso queira pode alterar o texto entre aspas)
pyautogui.write("Envio Teste")
TEMPO_CARREGAMENTO = 4
time.sleep(TEMPO_CARREGAMENTO)
pyautogui.press("tab")
TEMPO_CARREGAMENTO = 5
time.sleep(TEMPO_CARREGAMENTO)

# A linha seguinte corresponde ao corpo do email, caso prefira pode alterar o texto entre aspas).
pyautogui.write("Segue o arquivo solicitado.")
TEMPO_CARREGAMENTO = 4
time.sleep(TEMPO_CARREGAMENTO)

# As três seguinte linhas correspondem ao caminho percorrido para chegar na opção de anexar arquivos.
pyautogui.press("tab")
pyautogui.press("tab")
pyautogui.press("tab")
TENPO_CARREGAMENTO = 2
time.sleep(TEMPO_CARREGAMENTO)
pyautogui.press("enter")
TEMPO_CARREGAMENTO = 5
time.sleep(TEMPO_CARREGAMENTO)
# A linha seguinte corresponde a uma variável para armazenar o caminho do arquivo que deseja enviar.
CAMINHO_ARQUIVO = r"SUBSTITUA_PELO_CAMINHO_DO_ARQUIVO"
pyperclip.copy(CAMINHO_ARQUIVO)
time.sleep(5)
pyautogui.hotkey("ctrl", "v")
pyautogui.press("enter")
time.sleep(10)
pyautogui.press("tab")
pyautogui.press("enter")