from dataclasses import dataclass
from datetime import date
from typing import Optional

@dataclass
class Uye:
    uye_id: str
    ad_soyad: str
    aktif: bool=True

    def bilgileri(self) -> str:
        return f"{self.uye_id} {self.ad_soyad}"

@dataclass
class Kitap:
    kitap_id: str
    baslik: str
    yazar: str
    stok: int=1

@dataclass
class Odunc:
    odunc_id: str
    uye_id: str
    kitap_id: str
    alis_tarihi: date
    teslim_tarihi: Optional[date] = None

    def iade_edildi_mi(self)->bool:
        return self.teslim_tarihi is not None