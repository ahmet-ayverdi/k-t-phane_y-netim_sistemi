Projeye başlarken önce sistemde hangi verilere ihtiyacım olacağını belirledim (uye_id, kitap_id, teslim_tarihi gibi alanlar). Ardından kodun tek dosyaya yığılmaması için şu sırayla ilerledim:

model.py: Belirlediğim alanlara göre Uye, Kitap ve Odunc sınıflarını oluşturdum.

cekirdek.py: Gecikme gününü ve Decimal kullanarak kuruş hatası olmadan ceza tutarını hesaplayan fonksiyonları yazdım.

tests/test_cekirdek.py: Farklı gün senaryoları için parametrize ve hatalı tarih girişleri için raises kullanarak testlerimi yazdım.

veri.py: CSV dosyalarını okuyan, dosya/başlık hatalarını yakalayan ve bozuk satırları çökmeden atlayıp sayısını bildiren yapıyı kurdum.

rapor.py, menu.py, __main__.py: Sonuçları ekrana ve JSON'a aktaran raporlama kısmını, menülü döngüyü ve komut satırı parametrelerini ekledim.


Klasör yapısını katmanlara bölme, pytest test dekoratörlerinin kullanımı ve CSV'deki bozuk satırları ayıklama kısımlarında yapay zekâdan destek aldım.

