# -*- coding: utf-8 -*-
"""mertcilingir.org — aynı işletme, farklı menü adları ve farklı anlatım.
Yalnızca MC_ALAN ile derlenen ikinci alan adında kullanılır (icerik.py'deki aynı adlı değerlerin yerine geçer).
Kural: icerik.py'deki doğrulanmış bilgilerin dışına çıkma (yeni süre, fiyat, yıl iddiası yok)."""

SLOGAN = "Çilingir hattı"
TITLE = "Çilingir Hattı 7/24 | Ev, İşyeri ve Oto Kapı Açma | Mert Çilingir"
DESC = ("Kilitli kapı, araçta unutulan anahtar, bozulan barel: 7/24 çilingir hattına ulaşın. "
        "Kimlik teyidiyle kapı açma, kilit ve barel değişimi, anahtar kopyalama. 0554 202 10 90")

HIZMETLER = [
    ("kapi", "Kilitli Kapı Açma", "Anahtar içeride kaldıysa ya da kilit dönmüyorsa, kapıyı kilidi mümkün olduğunca koruyarak açıyoruz.", "ev-kapisi"),
    ("arac", "Oto Çilingir", "Araçta unutulan anahtar veya çalışmayan kumanda için kapıyı özel aparatla, gövdeye özen göstererek açıyoruz.", "arac-kapisi"),
    ("kilit", "Barel ve Kilit Yenileme", "Taşındınız, anahtar kayboldu ya da kilit kırıldı mı? Barel veya kilit değişir, yeni anahtarlar yanınızda denenir.", "barel"),
    ("celik", "Çelik Kapı Servisi", "Çelik kapıda kilit gövdesi ve barel değişimi, takılan kilidin onarımı, kol ve dil ayarı.", "celik-kapi"),
    ("anahtar", "Yedek Anahtar", "Ev ve işyeri için yedek anahtar çoğaltma. Çipli ya da kumandalı oto anahtarı için marka-model bilgisiyle sorun.", "anahtar"),
    ("kasa", "Kasa ve Dükkân Kilitleri", "Çelik kasa açma, dükkân ve depo kilitleri; işyeri sahibinin onayı ve sahiplik belgesiyle.", "kasa"),
]

GUVEN = [
    ("kimlik", "Önce kimlik, sonra kapı", "Evde kimlik ve adres, araçta ruhsat ile sahipliği teyit etmeden kapı açılmaz."),
    ("ucret", "Ücret baştan belli", "Kapının, kilidin ya da aracın tipine göre ücret önce telefonda, sonra yerinde net söylenir."),
    ("anahtar", "Kilidi koruyan yöntem", "İlk tercih kilidi bozmadan açmaktır; değişim gerekiyorsa nedenini anlatır, onayınızı alırız."),
    ("onay", "Yanınızda deneme", "İş bitince kilit ve anahtarların hepsi gözünüzün önünde denenir."),
]

ADIMLAR = [
    ("Telefonla ulaşın", "Adresi, kapının ya da aracın tipini ve yaşadığınız sorunu kısaca anlatın."),
    ("Ücreti ve süreyi öğrenin", "Yaklaşık ücret ve ustanın ne zaman gelebileceği telefonda söylenir."),
    ("Teyit, ardından açma", "Kimlik veya ruhsat kontrolünden sonra kapı açılır; gerekirse kilit yenilenir."),
    ("Deneyip teslim alın", "Kilit ve anahtarlar denenir, kapınız çalışır şekilde size bırakılır."),
]

ILKELER = [
    ("usta", "Karşınızda usta var", "Aradığınızda işi yapacak kişiyle konuşursunuz: Muhammet Ürgün. Arada çağrı merkezi yok."),
    ("ucret", "Siz onaylamadan işlem yok", "Ücreti duyup kabul etmeden hiçbir kilit sökülmez ya da değiştirilmez."),
    ("kilit", "Seçim sizin", "Yeni kilit veya barel gerekiyorsa seçenekler farklarıyla anlatılır, karar sizindir."),
    ("kalkan", "Bilgileriniz sizde kalır", "Adres ve kilit bilgileriniz yalnızca bu iş için kullanılır."),
]

BOLGELER = [
    ("Menderes", "Cumaovası'ndan sahil köylerine kadar ev, işyeri ve araç kapısı için çilingir.",
     ["Cumaovası", "Görece", "Gümüldür", "Özdere", "Değirmendere", "Tekeli", "Kuyucak", "Ahmetbeyli", "Barbaros", "Ataköy"]),
    ("Gaziemir", "Apartman, site ve sanayi bölgesinde kilitli kapı açma, barel ve kilit yenileme.",
     ["Sarnıç", "Aktepe", "Emrez", "Gazikent", "Irmak", "Atıfbey", "Binbaşı Reşatbey", "Dokuz Eylül", "Zafer", "Beyazevler"]),
    ("Torbalı", "Torbalı merkez, Ayrancılar, Pancar ve çevresinde ev, dükkân ve oto çilingir.",
     ["Torbalı Merkez", "Ayrancılar", "Pancar", "Yazıbaşı", "Tepeköy", "Subaşı", "Çaybaşı", "Arslanlar", "Dağkızılca"]),
]

SSS = [
    ("Kapıyı açtırırken ne göstermem gerekir?", "Kapı açıldıktan sonra kimliğinizle orada oturduğunuzu ya da evin size ait olduğunu göstermeniz yeterli. Kimlik içerideyse açıldıktan sonra gösterebilirsiniz."),
    ("Aracımın kapısı için ne istiyorsunuz?", "Ruhsat ve kimlik. Ruhsat araçtaysa kapı açıldıktan sonra kontrol edilir."),
    ("Ücreti nasıl öğrenirim?", "Kapının, kilidin, aracın tipine ve adrese göre değişir. Telefonda yaklaşık ücreti, yerinde kesin ücreti işe başlamadan söyleriz."),
    ("Gece veya uzak bir adres için fark var mı?", "Saat ya da mesafe nedeniyle bir fark olacaksa bu da önceden söylenir; iş bittikten sonra önceden konuşulmamış bir ücret istenmez."),
    ("Kilidim zarar görür mü?", "İlk olarak kilidi bozmadan açmayı deneriz. Bazı yüksek güvenlikli barellerde bu mümkün olmayabilir; o zaman değişim gerektiğini önceden söyler, onayınızı alırız."),
    ("Anahtarı kaybettim, barel değişmeli mi?", "Anahtarın kimde olduğunu bilmiyorsanız güvenlik için barel değişimi önerilir; kilidin tamamını değiştirmekten daha ekonomiktir."),
    ("Bayramda ya da gece gelir misiniz?", "Evet, 7/24 ulaşabilirsiniz; gece, hafta sonu ve bayramlarda da arayabilirsiniz."),
    ("Hangi ilçelere geliyorsunuz?", "Menderes, Gaziemir ve Torbalı'nın mahallelerine geliyoruz. Adresinizi söylediğinizde ne zaman gelinebileceğini bildiririz."),
]

M = dict(
    menu_hizmet="Neler Yapıyoruz", menu_guven="Kimlik Teyidi", menu_nasil="Süreç", menu_bolge="İlçeler", menu_soru="S.S.S.",
    menu_ara="Hemen Ara", tepe_kucuk="Çilingir hattı · 7/24",
    id_hizmet="neler-yapiyoruz", id_guven="kimlik-teyidi", id_nasil="surec", id_bolge="ilceler", id_soru="sss",
    giris_ust="Çilingir hattı · gece gündüz",
    h1='Anahtar içeride mi kaldı? <em>Çilingir hattı</em> 7/24 açık',
    giris="Kilitli ev ve işyeri kapıları, araçta unutulan anahtarlar, yenilenmesi gereken barel ve kilitler. Gece, hafta sonu, bayram fark etmez; arayın, kapınızı kilidi koruyarak açalım.",
    giris_ara="Ustayı ara", rozet1="Ev, işyeri ve oto çilingir", rozet2="Kimlik ve ruhsat kontrolü", saat_alt="gece · hafta sonu · bayram",
    hiz_ust="Neler yapıyoruz", hiz_h2="Kilitli kapıdan yedek anahtara kadar",
    hiz_p="Hangi kapı ya da kilit olursa olsun aynı numarayı arayın; ücreti ve ne zaman gelinebileceğini hemen söyleyelim.", hiz_link="Ustayı arayın →",
    guv_ust="Kimlik teyidi", guv_h2="Kapıyı yalnızca sahibine açıyoruz",
    guv_p="Hızlı açmak kadar doğru kişiye açmak da önemli. Bu yüzden her işte aşağıdaki dört kurala uyuyoruz.",
    guv_not_b="Sahiplik kontrolü", guv_not="Kime ait olduğu doğrulanamayan kapı ve araç açılmaz.",
    nas_ust="Süreç", nas_h2="Aramadan teslime dört adım", nas_p="Ücreti duyup onay vermeden hiçbir kilit sökülmez.",
    bol_ust="İlçeler", bol_h2="Menderes, Gaziemir ve Torbalı'da çilingir hattı",
    bol_p="Adresinizi söyleyin, ustanın ne zaman gelebileceğini hemen bildirelim. Hizmet verdiğimiz ilçe ve mahalleler:",
    bol_ek=" çilingir hattı", bol_ara=" için ustayı ara",
    sss_ust="S.S.S.", sss_h2="En çok sorulan sorular", sss_p="Burada olmayan bir sorunuz varsa doğrudan ustaya sorun.",
    dikkat="<b>Kapı kapandı, içeride önemli bir durum mu var?</b> Ocakta yemek, açık musluk ya da içeride küçük çocuk varsa aradığınızda bunu ilk söyleyin. Acil bir durumda 112'yi arayın.",
    cag_h2="Kapı kapandıysa çilingir hattını arayın", cag_p="Adresi ve sorunu anlatın; ücreti ve geliş zamanını hemen söyleyelim.",
    cag_wa="WhatsApp ile yazın", kunye="İşletme bilgileri",
    dip_p="{slogan}: kilitli kapı ve oto kapı açma, barel ve kilit yenileme, çelik kapı servisi, yedek anahtar. Usta {usta}.",
    dip_hizmet="Neler yapıyoruz", dip_bolge="İlçeler", dip_ulas="İletişim", dip_bilgi="Sayfalar", dip_wa="WhatsApp ile yazın",
    dip_not="Kapı ve araç açma, sahiplik kontrolünden sonra yapılır.", mobil_ara="Ustayı ara",
)
