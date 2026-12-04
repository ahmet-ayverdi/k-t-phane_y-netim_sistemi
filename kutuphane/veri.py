import csv
from datetime import date, datetime
from pathlib import Path
from kutuphane.model import Kitap, Odunc, Uye


def tarih_coz(metin: str) -> date:
    temiz = metin.strip()
    if not temiz:
        raise ValueError("Tarih alanı boş olamaz.")
    return datetime.strptime(temiz, "%Y-%m-%d").date()


def _baslik_dogrula(
    mevcut_basliklar: list[str] | None, beklenen_basliklar: set[str], dosya_adi: str
) -> None:

    if not mevcut_basliklar or not beklenen_basliklar.issubset(set(mevcut_basliklar)):
        raise ValueError(
            f"{dosya_adi} başlıkları hatalı. Beklenen sütunlar: {sorted(beklenen_basliklar)}"
        )


def uyeleri_oku(dosya_yolu: Path) -> tuple[list[Uye], int]:
    if not dosya_yolu.exists():
        raise FileNotFoundError(f"Üye dosyası bulunamadı: {dosya_yolu}")

    uyeler: list[Uye] = []
    atlanan = 0

    with open(dosya_yolu, mode="r", encoding="utf-8", newline="") as dosya:
        okuyucu = csv.DictReader(dosya)
        _baslik_dogrula(
            list(okuyucu.fieldnames) if okuyucu.fieldnames else None,
            {"uye_id", "ad_soyad", "aktif"},
            dosya_yolu.name,
        )

        for satir in okuyucu:
            try:
                uye_id = (satir.get("uye_id") or "").strip()
                ad_soyad = (satir.get("ad_soyad") or "").strip()
                aktif_str = (satir.get("aktif") or "").strip().lower()

                if not uye_id or not ad_soyad:
                    raise ValueError("Zorunlu üye alanı boş.")
                if aktif_str not in {"true", "false", "1", "0", "evet", "hayir", "hayır"}:
                    raise ValueError("Geçersiz aktiflik değeri.")

                aktif = aktif_str in {"true", "1", "evet"}
                uyeler.append(Uye(uye_id=uye_id, ad_soyad=ad_soyad, aktif=aktif))
            except (ValueError, TypeError):
                atlanan += 1

    return uyeler, atlanan


def kitaplari_oku(dosya_yolu: Path) -> tuple[list[Kitap], int]:
    if not dosya_yolu.exists():
        raise FileNotFoundError(f"Kitap dosyası bulunamadı: {dosya_yolu}")

    kitaplar: list[Kitap] = []
    atlanan = 0

    with open(dosya_yolu, mode="r", encoding="utf-8", newline="") as dosya:
        okuyucu = csv.DictReader(dosya)
        _baslik_dogrula(
            list(okuyucu.fieldnames) if okuyucu.fieldnames else None,
            {"kitap_id", "baslik", "yazar", "stok"},
            dosya_yolu.name,
        )

        for satir in okuyucu:
            try:
                kitap_id = (satir.get("kitap_id") or "").strip()
                baslik = (satir.get("baslik") or "").strip()
                yazar = (satir.get("yazar") or "").strip()
                stok = int((satir.get("stok") or "").strip())

                if not kitap_id or not baslik or not yazar or stok < 0:
                    raise ValueError("Geçersiz veya eksik kitap bilgisi.")

                kitaplar.append(
                    Kitap(kitap_id=kitap_id, baslik=baslik, yazar=yazar, stok=stok)
                )
            except (ValueError, TypeError):
                atlanan += 1

    return kitaplar, atlanan


def oduncleri_oku(dosya_yolu: Path) -> tuple[list[Odunc], int]:

    if not dosya_yolu.exists():
        raise FileNotFoundError(f"Ödünç dosyası bulunamadı: {dosya_yolu}")

    oduncler: list[Odunc] = []
    atlanan = 0

    with open(dosya_yolu, mode="r", encoding="utf-8", newline="") as dosya:
        okuyucu = csv.DictReader(dosya)
        _baslik_dogrula(
            list(okuyucu.fieldnames) if okuyucu.fieldnames else None,
            {"odunc_id", "uye_id", "kitap_id", "alis_tarihi", "teslim_tarihi"},
            dosya_yolu.name,
        )

        for satir in okuyucu:
            try:
                odunc_id = (satir.get("odunc_id") or "").strip()
                uye_id = (satir.get("uye_id") or "").strip()
                kitap_id = (satir.get("kitap_id") or "").strip()
                alis_str = (satir.get("alis_tarihi") or "").strip()
                teslim_str = (satir.get("teslim_tarihi") or "").strip()

                if not odunc_id or not uye_id or not kitap_id or not alis_str:
                    raise ValueError("Zorunlu ödünç alanı boş.")

                alis_tarihi = tarih_coz(alis_str)
                teslim_tarihi = tarih_coz(teslim_str) if teslim_str else None

                if teslim_tarihi is not None and teslim_tarihi < alis_tarihi:
                    raise ValueError("Teslim tarihi alış tarihinden önce olamaz.")

                oduncler.append(
                    Odunc(
                        odunc_id=odunc_id,
                        uye_id=uye_id,
                        kitap_id=kitap_id,
                        alis_tarihi=alis_tarihi,
                        teslim_tarihi=teslim_tarihi,
                    )
                )
            except (ValueError, TypeError):
                atlanan += 1

    return oduncler, atlanan