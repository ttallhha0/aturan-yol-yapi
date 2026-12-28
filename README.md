# Aturan Yol Yapı web sitesi

Hazır HTML dosyaları doğrudan yayınlanır. Sayfalar `kaynak/uret.py` ile üretilir.

- Proje eklemek: `kaynak/projeler.json` dosyasına satır ekleyin, `python3 kaynak/uret.py` çalıştırın. Yeni bir il eklenirse `kaynak/harita.svg` içinde de işaretlenmesi gerekir.
- Kendi alan adına geçerken: `uret.py` içinde `TABAN` değerini `/` yapın ve `noindex` satırını kaldırın.

İl sınırları: [cihadturhan/tr-geojson](https://github.com/cihadturhan/tr-geojson)
