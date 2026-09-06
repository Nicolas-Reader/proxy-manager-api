from random import choice, randint
from typing import Literal
from uuid import uuid4

ANDROID_DEVICE_MODELS = [
    # Model1, Model2 <- # Company_Name
    "SM-S921B", "SM-S928B", "SM-S911B", "SM-S918B", "SM-A556B", "SM-A546B", "SM-A346B", # Samsung
    "Pixel 9", "Pixel 9 Pro", "Pixel 9 Pro XL", "Pixel 8", "Pixel 8 Pro", "Pixel 7", "Pixel 7 Pro", # Google
    "2312DRA50G", "23090RA98G", "22101316G", "2201116SG", # Xiaomi
    "2312DRA50C", "23053RN02A", "22101316UG", # Redmi
    "23122PCD1G", "23049PCD8G", "22111317PG", # POCO
    "CPH2581", "CPH2609", "CPH2449", "CPH2573", # OnePlus
    "ELS-NX9", "NOH-NX9", "ANA-NX9", # Huawei
    "CLK-NX1", "REA-NX9", "LGE-NX9", # Honor
    "CPH2481", "CPH2525", "CPH2631", # OPPO
    "XT2343-2", "XT2403-2", "XT2315-4", # Motorola
    "A063", "A142", # Nothing
    "XQ-EC54", "XQ-DQ54", "XQ-CT54", # Sony
]

class DeviceHeaders:
    def __init__(self, os: Literal["win10", "win11", "Android"], proxy_app: str = "Happ"):
        self.__os = os
        self.__proxy_app = proxy_app

    @classmethod
    def from_random_data(cls):
        return cls(choice(["win10", "win11", "Android"]))

    @property
    def __version(self) -> str:
        # Only Happ versions are added
        if self.__proxy_app != "Happ":
            return f"1.0.{randint(1, 10)}"

        if self.__os.startswith("win"):
            return choice(['2.16.2', '2.15.0', '2.14.0', '2.12.0', '2.11.0',
                           '2.10.0', '2.9.1', '2.9.0', '2.8.0', '2.7.0'])
        elif self.__os == "Android":
            return choice(["4.1.0", "4.0.1", "3.26.3", "3.26.2", "3.25.1",
                          "3.24.1", "3.23.0", "3.22.1", "3.21.1", "3.21.0"])
        else:
            return "1.0"

    @property
    def os_version(self) -> str:
        match self.__os:
            case "win10":
                return f"10_10.0.{randint(19045, 19144)}"
            case "win11":
                return f"11_10.0.{randint(22000, 22100)}"
            case "Android":
                return str(randint(8, 15))
            case _:
                return f"1.0.0.{randint(1, 100)}"

    def generate_user_agent(self) -> str:
        agent_os = "Windows" if self.__os.startswith('win') else self.__os

        return f"{self.__proxy_app}/{self.__version}/{agent_os}/{randint(2000000000000, 3000000000000)}"

    @staticmethod
    def generate_pc_model(self) -> str:
        digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

        pc_code = ""
        dec_pc_code = randint(2302946863, 78364164095)

        while dec_pc_code:
            dec_pc_code, remainder = divmod(dec_pc_code, 36)
            pc_code += digits[remainder]

        return f"DESKTOP-{pc_code}_x86_64"

    @property
    def os_model(self):
        if self.__os.startswith('win'):
            return self.generate_pc_model()
        return choice(ANDROID_DEVICE_MODELS)

    def generate(self):
        return {
            "User-Agent": self.generate_user_agent(),
            "X-App-Version": self.__version,
            "X-Device-Os": "Windows" if self.__os.startswith('win') else self.__os,
            "X-Device-Model": self.os_model,
            "X-Hwid": str(uuid4()),
            "X-Ver-Os": self.os_version,
            "X-Device-Locale": "RU",
            "Connection": "Keep-Alive",
            "Accept-Encoding": "gzip, deflate",
            "Accept-Language": "ru-RU,en,*"
        }
