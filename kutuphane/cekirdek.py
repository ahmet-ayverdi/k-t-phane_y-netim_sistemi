from datetime import date
from decimal import Decimal
from model import Odunc

gün_limiti: int=14
günlük_ceza: Decimal=Decimal("2.50")

def gecikme_günü_hesaplama(alis_tarihi: date,teslim_tarihi: date,gün_limiti: int=14)->int:
    if teslim_tarihi < alis_tarihi:
        raise ValueError("teslim tarihi alış tarihinden küçük olamaz")

    geçen_gün= (teslim_tarihi - alis_tarihi).days
    return max(0,geçen_gün-gün_limiti)

def ceza_hesaplama(geçen_gün:int,gunlük_ceza:Decimal=Decimal("2.50"))-> Decimal:
    if geçen_gün<0:
        raise ValueError("gecikme günü negatif olamaz")
    return Decimal(geçen_gün)*gunlük_ceza

def odunc_durumu_hesapla(odunc:Odunc, bugün:date)-> tuple[int,Decimal]:
    if odunc.iade_edildi_mi() is True:
        referans_tarihi=odunc.teslim_tarihi

    else :
        referans_tarihi=bugün

    gecikme=gecikme_günü_hesaplama(odunc.alis_tarihi, referans_tarihi)
    ceza= ceza_hesaplama(gecikme)
    return gecikme,ceza
def uye_toplam_ceza(oduncler:list[Odunc],uye_id:str,bugün:date)-> Decimal:
    toplam=Decimal("0.00")
    for odunc in oduncler:
        if Odunc.uye_id == uye_id:
            ceza=odunc_durumu_hesapla(odunc,bugün)
            toplam+=ceza
    return toplam