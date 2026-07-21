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
# Acessando o site do Gmail, caso utilize outro serviço de email, substitua o link abaixo
pyautogui.write("https://accounts.google.com")
pyautogui.press("enter")
TEMPO_CARREGAMENTO = 5
time.sleep(TEMPO_CARREGAMENTO)
pyautogui.click(x=1791, y=139)
time.sleep(2)
pyautogui.click(x=1534, y=430)
time.sleep(5)
pyautogui.click(x=123, y=240)
time.sleep(5)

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
caminho = (r"C:\Users\Ana\OneDrive\Documentos\Programação - curso\Grafico (teste).png")
pyperclip.copy(caminho)
time.sleep(5)
pyautogui.hotkey("ctrl", "v")
pyautogui.press("enter")
time.sleep(10)
pyautogui.press("tab")
pyautogui.press("enter")