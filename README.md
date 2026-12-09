# Tracktion Waveform 14 — Türkçe Dil Paketi (Turkish Localization)

**Tracktion Waveform 14 (Free & Pro)** için topluluk tarafından hazırlanmış **%100 Türkçe** arayüz çeviri paketi (**8.025 satır**).

Waveform 14, harici `Translations` klasöründen dil dosyası yüklemeyi desteklemediği ve yalnızca dahili dil tamponlarını okuduğu için bu paket, açık kaynaklı Python betiği aracılığıyla kullanıcının kendi yasal `Waveform 14.exe` kurulumundaki `Japanese` dil tamponunu `Turkish.lang` ile değiştirir. Böylece **Ayarlar → Dil (Language)** menüsünde doğrudan **`Turkish`** seçeneği görünür.

---

## Özellikler

- **8.025 / 8.025** tam kapsamlı arayüz çevirisi
- Tutarlı Türkçe DAW terimleri (*Kanal, Düzenleme, Klip, Otomasyon, Oynatma İmleci, Zaman Esnetme, İşle/Render* vb.)
- **Sürüm bağımsız dinamik tarama:** Sabit dosya adresi yerine dil tamponunu otomatik bulur
- **Otomatik yedekleme:** Kurulumdan önce orijinal dosyayı `Waveform 14.exe.orig.bak` olarak saklar
- **Tek tıkla geri alma:** `kaldir.bat` ile saniyeler içinde orijinal imzalı dosyaya dönülebilir
- **%100 açık kaynak:** Hiçbir derlenmiş `.exe` veya kapalı dosya içermez

---

## Gereksinimler

- Windows 10 / 11 (64-bit)
- Kurulu **Tracktion Waveform 14** (Free veya Pro)
- **Python 3.8+** (`python --version` ile kontrol edebilirsiniz)

---

## Kurulum (Tek Tık)

1. Bu depoyu indirin (**Code → Download ZIP**) ve bir klasöre çıkarın.
2. **`kur.bat`** dosyasına çift tıklayın ve çıkan Windows yönetici izni (UAC) penceresinde **Evet** deyin.
3. Betik otomatik olarak:
   - Açık olan Waveform 14'ü kapatır,
   - Orijinal `Waveform 14.exe` yedeğini alır,
   - `Turkish.lang` dosyasını uygular ve dili `Turkish` olarak ayarlar,
   - Waveform 14'ü Türkçe olarak başlatır.

### Komut Satırından (Opsiyonel)

```powershell
# Değişiklik yapmadan uyumluluk testi:
python patch_waveform14.py --check

# Kurulum (Yönetici PowerShell):
python patch_waveform14.py

# Orijinale geri dönme (Yönetici PowerShell):
python patch_waveform14.py --restore
```

---

## Kaldırma / Orijinale Dönme

**`kaldir.bat`** dosyasına çift tıklayıp yönetici izni vermeniz yeterlidir; orijinal `Waveform 14.exe.orig.bak` dosyası geri yüklenir ve dil `English` olarak sıfırlanır.

---

## Yasal Uyarı (Disclaimer)

- Bu proje **resmi olmayan bir topluluk yerelleştirme çalışmasıdır** ve **Tracktion Corporation** ile hiçbir resmi bağlantısı yoktur.
- Depoda Tracktion'a ait hiçbir telifli çalıştırılabilir dosya (`.exe` / `.dll`) **bulunmamaktadır**; yalnızca özgün Türkçe çeviri metni ve açık kaynaklı yama betiği yer alır.
- Herhangi bir lisans, abonelik veya DRM mekanizmasına **dokunmaz**; yalnızca arayüz dil metnini değiştirir.
- `.exe` içindeki dil metni değiştiği için dosyanın dijital (Authenticode) imzası geçersiz görünür; bu beklenen bir durumdur ve `kaldir.bat` ile orijinal imzalı dosya her an geri yüklenebilir.

## İletişim & Geri Bildirim

Çeviri önerileri, hata bildirimleri veya sorularınız için:
- **Telegram:** [@kaelflniste](https://t.me/kaelflniste)
- **GitHub Issues:** Bu depo üzerinden yeni bir *Issue* açabilirsiniz.

## Lisans

Bu projedeki çeviri dosyası ve betikler [MIT Lisansı](LICENSE) altında sunulmaktadır.
