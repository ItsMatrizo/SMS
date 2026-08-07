from concurrent.futures import ThreadPoolExecutor, as_completed
from pystyle import Col
from colorama import Fore
from typing import Optional, Union

class Handler:
    def __init__(self) -> None:
        self.sms, self.call = [], []
        self.max_workers = 20   # safe for Render free tier

    def sms_api(self, func):
        self.sms.append(func)

    def call_api(self, func):
        self.call.append(func)

    def send_sms(self, num: str, proxies: Optional[dict] = None):
        self._send_batch(self.sms, num, proxies)

    def send_call(self, num: str, proxies: Optional[dict] = None):
        self._send_batch(self.call, num, proxies)

    def _send_batch(self, api_list, num, proxies):
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            futures = {
                executor.submit(self._launcher, func, num, proxies): func
                for func in api_list
            }
            for future in as_completed(futures):
                # The _launcher already prints, so we just consume the future
                pass

    def _launcher(self, func: callable, num: str, proxies: Union[dict, None]):
        try:
            func(num, proxies)
            print(f"{Col.green}[+]{Fore.LIGHTMAGENTA_EX} Sent {Col.light_blue}{func.__name__}")
        except Exception as e:
            print(f"{Col.red}[-]{Fore.LIGHTBLACK_EX} Failed to send {Col.yellow}{func.__name__} – {e}")

    @property
    def sms_api_count(self):
        return len(self.sms)

    @property
    def call_api_count(self):
        return len(self.call)