# -*- coding: utf-8 -*-
"""Mert Çilingir — tüm ayarlar ve metinler.
Kurallar:
  * Doğrulanmamış iddia (dakika, yıl, garanti süresi, fiyat, yorum, puan) yazılmaz.
  * Ücret işe başlamadan bildirilir; onay olmadan işlem yapılmaz.
  * Kapı/araç açma kimlik ve sahiplik teyidiyle yapılır.
"""

# ---------------- AYARLAR ----------------
FIRMA = "Mert Çilingir"
YETKILI = "Muhammet Ürgün"
ALAN = "https://mertcilingir.com"
TEL = "0554 202 10 90"
WHATSAPP = ""       # boşsa TEL kullanılır
UNVAN = ""          # resmi ticari unvan (varsa)
ADRES = ""          # açık adres (varsa)
SAAT = "7/24 hizmet"     # kullanıcı onayı 2026-11-26
EPOSTA = ""
GTM = "GTM-5PMNHWKR"   # Muhammet Ürgün hesabı; GA4 G-M1MMTDK5KX + Ads AW-18597592905 + dönüşümler GTM içinde
ADS = ""   # doğrudan gtag kapalı: Ads etiketi GTM içinde (AW-18597592905), çift sayım olmasın
# Dönüşüm etiketleri Ads'te dönüşüm işlemi açılınca "AW-…/xxxx" biçiminde buraya yazılır; boşken yalnız olay gönderilir
ADS_ARAMA = ""
ADS_WHATSAPP = ""
GSC_DOGRULAMA = "e9VIEzvsFpM7yAsNVdWsOZIykLfWB_5tZXU0zTvfdqU"   # Search Console (muhammeturgun045) meta doğrulama
ANTICLICK = """<script src="https://anticlick.com.tr/anticlick.js"
  data-key="cf_live_922acd0e2459cc14e54014c40a155b67a320"
  data-campaign="yaz-kampanyasi"
  data-protect-forms="true"
  data-protect-gtag="true"
  async></script>"""   # kullanıcının AntiClick kodu (2026-11-26)
# -----------------------------------------

SLOGAN = "En yakın çilingir"
ILCELER = "Menderes, Gaziemir ve Torbalı"   # yalnız bölgeler bölümünde ve şemada
TITLE = "En Yakın Çilingir 7/24 | Kapı ve Oto Kapı Açma | " + FIRMA
DESC = ("En yakın çilingir 7/24 yanınızda: ev kapısı açma, araç kapısı açma, kilit ve barel değişimi, "
        "çelik kapı kilidi ve anahtar kopyalama. Ücret işe başlamadan bildirilir. " + TEL)

# hizmetler (ikon, başlık, metin, görsel dosya adı)
HIZMETLER = [
    ("kapi", "Ev Kapısı Açma", "Kapıda kaldıysanız, anahtar içeride unutulduysa ya da kilit kilitlendiyse kapı, kilide en az zarar verecek yöntemle açılır.", "ev-kapisi"),
    ("arac", "Araç Kapısı Açma", "Anahtar araçta kaldıysa veya kumanda çalışmıyorsa otomobil kapısı özel aparatlarla, kaporaya zarar vermeden açılmaya çalışılır.", "arac-kapisi"),
    ("kilit", "Kilit ve Barel Değişimi", "Anahtar kaybı, taşınma ya da kırılan kilit sonrası barel ve kilit değişimi; yeni anahtarlar yerinde denenerek teslim edilir.", "barel"),
    ("celik", "Çelik Kapı Kilidi", "Çelik kapı kilit gövdesi ve barel değişimi, sıkışan kilit tamiri, kapı kolu ve dil ayarı.", "celik-kapi"),
    ("anahtar", "Anahtar Kopyalama", "Ev ve işyeri anahtarı kopyalama. Çipli ve kumandalı oto anahtarları için aracınızın marka ve modeliyle bilgi alın.", "anahtar"),
    ("kasa", "Kasa ve İşyeri Kilitleri", "Çelik kasa açma, dükkân ve depo kapı kilitleri; sahiplik belgesiyle ve işyeri yetkilisinin onayıyla.", "kasa"),
]

# güvenli kapı açma (kurumsal bölüm)
GUVEN = [
    ("kimlik", "Kimlik ve sahiplik teyidi", "Ev kapısı açılmadan önce kimlik ve adres, araç kapısı açılmadan önce ruhsat ile sahiplik teyit edilir."),
    ("ucret", "Ücret işe başlamadan", "Kapı, kilit ve araç tipine göre ücret önce telefonda, sonra yerinde açıkça söylenir."),
    ("anahtar", "Önce bozmadan açma", "Kilidi bozmadan açma yöntemleri denenir; değişim gerekirse nedeni anlatılır ve onayınız alınır."),
    ("onay", "Denenerek teslim", "Kapı açıldıktan veya kilit değiştikten sonra kilit ve tüm anahtarlar yanınızda denenir."),
]

ADIMLAR = [
    ("Arayın ya da yazın", "Adresinizi, kapı ya da araç tipini ve sorunu kısaca söyleyin."),
    ("Ücret ve yol bilgisi", "Yaklaşık ücret ve ne zaman gelinebileceği telefonda bildirilir."),
    ("Teyit ve açma", "Kimlik veya ruhsat teyidinden sonra kapı açılır, gerekirse kilit değişir."),
    ("Kontrol ve teslim", "Kilit ve anahtarlar denenir, iş çalışır hâlde teslim edilir."),
]

ILKELER = [
    ("usta", "Ustayla doğrudan görüşme", "Telefonu açan, işi yapan ustadır: " + YETKILI + ". Aracı çağrı merkezi yoktur."),
    ("ucret", "Onaysız işlem yok", "Ücreti duymadan ve onay vermeden hiçbir kilit sökülmez, değiştirilmez."),
    ("kilit", "Kilit seçimi sizde", "Değişimde barel ve kilit seçenekleri farklarıyla anlatılır; ihtiyacınıza uygun olanı siz seçersiniz."),
    ("kalkan", "Gizlilik", "Adresiniz ve kilit bilgileriniz yalnızca bu iş için kullanılır, kimseyle paylaşılmaz."),
]

# hizmet bölgeleri: ilçe -> (kısa açıklama, mahalle/semt listesi)
BOLGELER = [
    ("Menderes", "Cumaovası merkezden sahil yerleşimlerine kadar ev, işyeri ve araç kapısı açma.",
     ["Cumaovası", "Görece", "Gümüldür", "Özdere", "Değirmendere", "Tekeli", "Kuyucak", "Ahmetbeyli", "Barbaros", "Ataköy"]),
    ("Gaziemir", "Apartman daireleri, siteler ve sanayi bölgesinde kapı açma, kilit ve barel değişimi.",
     ["Sarnıç", "Aktepe", "Emrez", "Gazikent", "Irmak", "Atıfbey", "Binbaşı Reşatbey", "Dokuz Eylül", "Zafer", "Beyazevler"]),
    ("Torbalı", "Merkez, Ayrancılar ve Pancar başta olmak üzere ev, işyeri ve oto çilingir hizmeti.",
     ["Torbalı Merkez", "Ayrancılar", "Pancar", "Yazıbaşı", "Tepeköy", "Subaşı", "Çaybaşı", "Arslanlar", "Dağkızılca"]),
]

SSS = [
    ("Kapıyı açtırmak için ne gerekiyor?", "Kapı açıldıktan sonra kimliğinizle adresin size ait olduğunu ya da orada oturduğunuzu gösterebilmeniz yeterlidir. Kimlik içerideyse kapı açıldıktan sonra gösterebilirsiniz."),
    ("Araç kapısı açılırken ne isteniyor?", "Araç ruhsatı ve kimlik. Ruhsat aracın içindeyse, kapı açıldıktan sonra kontrol edilir."),
    ("Ücret ne kadar?", "Ücret kapının ve kilidin tipine, araç modeline ve adrese göre değişir. Telefonda yaklaşık ücret, yerinde kesin ücret işe başlamadan söylenir."),
    ("Gece ya da uzak adres için ek ücret var mı?", "Saat veya mesafe nedeniyle bir fark varsa bu da telefonda ve işe başlamadan söylenir. İş bittikten sonra önceden söylenmeyen bir ücret istenmez."),
    ("Kapı açılırken kilit zarar görür mü?", "Önce kilidi bozmadan açma denenir. Bazı yüksek güvenlikli barellerde bu mümkün olmayabilir; o durumda barel değişimi gerekeceği önceden söylenir ve onayınız alınır."),
    ("Anahtarımı kaybettim, bareli değiştirmeli miyim?", "Anahtarın kimin eline geçtiğini bilmiyorsanız güvenliğiniz için bareli değiştirmenizi öneririz. Barel değişimi kilidin tamamını değiştirmekten daha ekonomiktir."),
    ("Gece ya da bayramda da geliyor musunuz?", "Evet, 7/24 hizmet veriyoruz; gece, hafta sonu ve bayramlarda da arayabilirsiniz. Ücret ve geliş bilgisi yine işe başlamadan söylenir."),
    ("Hangi bölgelere geliyorsunuz?", "Menderes, Gaziemir ve Torbalı'nın mahallelerine geliyoruz. Adresinizi söylediğinizde ne zaman gelinebileceği telefonda bildirilir."),
]
