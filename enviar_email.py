import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart



EMAIL_REMETENTE = "Usuario11@gmail.com"
SENHA_APP = "Sua_Senha"  
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587


def enviar_email(destinatario, nome_jogador):
    try:
        
        msg = MIMEMultipart()
        msg["From"] = EMAIL_REMETENTE
        msg["To"] = destinatario
        msg["Subject"] = "Confirmação da sua inscrição"

     
        mensagem = f"""
Olá {nome_jogador}!

Sua inscrição foi confirmada com sucesso.  
Obrigado por participar do evento! 🎮🔥

Em breve você receberá mais informações.

Atenciosamente,  
Equipe do Evento
"""

        msg.attach(MIMEText(mensagem, "plain"))


        
        servidor = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        servidor.starttls()
        servidor.login(EMAIL_REMETENTE, SENHA_APP)
        servidor.sendmail(EMAIL_REMETENTE, destinatario, msg.as_string())
        servidor.quit()

        print(f"✔ Email enviado para {destinatario}!")

    except Exception as e:
        print("ERRO ao enviar e-mail:", e)



if __name__ == "__main__":
    email_destino = "Usuario11@gmail.com"
    nome = "Jogador Exemplo"

    enviar_email(email_destino, nome)

