from django.conf import settings
import requests as sorov



def send_check_tg(message):
    token = settings.TG_BOT_TOKEN
    user_id = 6424682345
    message = message
    url = f"https://api.telegram.org/bot{token}/sendMessage?chat_id={user_id}&text={message}&parse_mode=HTML"
        




    sorov.get(url)