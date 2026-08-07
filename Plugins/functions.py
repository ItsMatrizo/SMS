from pystyle import Col
from Plugins.api_list import handler
from colorama import Fore
from typing import Optional
from os import path
from random import choice
import threading

class Functions:

    @staticmethod
    def start(choice: str, number: str, spam_count: Optional[int] = 10,
              proxies: Optional[dict] = None, stop_event: Optional[threading.Event] = None):
        if Functions.proxy_state():
            proxies = {"http": Functions.get_proxy(), "https": Functions.get_proxy()}
            # Remove None values to avoid errors
            proxies = {k: v for k, v in proxies.items() if v is not None}
        else:
            proxies = None

        func = {
            "call": handler.send_call,
            "sms": handler.send_sms
        }

        count = {
            "call": handler.call_api_count,
            "sms": handler.sms_api_count
        }

        print(f"{Col.yellow}[!]{Col.green} Started sending {choice} with {Fore.LIGHTCYAN_EX}{count[choice]}{Col.green} apis")

        if spam_count == 0:
            # Infinite mode – check stop_event each iteration
            while True:
                if stop_event and stop_event.is_set():
                    print(f"{Col.yellow}[!]{Col.red} Stopped by user request")
                    break
                func[choice](number, proxies)
        else:
            for _ in range(spam_count):
                func[choice](number, proxies)

    @staticmethod
    def get_input(text: str, checker: callable = True):
        v = input(text)
        if not checker(v):
            while not checker(v):
                print(f"{Fore.LIGHTRED_EX}[!]{Fore.YELLOW} Try again")
                v = input(text)
        return v

    @staticmethod
    def proxy_state():
        return path.exists("./proxies.txt")

    @staticmethod
    def get_proxy():
        if path.exists("./proxies.txt"):
            with open("proxies.txt") as file:
                lines = file.read().splitlines()
                return choice(lines) if lines else None
        return None