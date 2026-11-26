# -*- coding: utf-8 -*-
"""Mert Çilingir — tek sayfa (7 bölüm) site üretici.
Çalıştır:  python -I -X utf8 _kaynak/build.py
Fotoğraflar: _kaynak/gorsel/ içine GORSEL-PROMPTLARI.md'deki adlarla (jpg/png/webp) koyun.
Ayarlar ve metinler: _kaynak/icerik.py"""
import json
import os
import sys
from html import escape as h
from urllib.parse import quote

KAYNAK = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(KAYNAK)
sys.path.insert(0, KAYNAK)
import icerik as I  # noqa: E402

# İkinci alan adı modu: MC_ALAN=https://mertcilingir.org MC_CIKTI=<klasör>
# Aynı içerik, tamamen bağımsız ikinci alan adı: kendi kanoniği, kendi damgası; .com'a hiçbir bağ yok.
ASIL = I.ALAN.rstrip("/") + "/"
YEDEK = bool(os.environ.get("MC_ALAN"))
if YEDEK:
    I.ALAN = os.environ["MC_ALAN"]
    I.GSC_DOGRULAMA = ""
    SITE = os.environ.get("MC_CIKTI") or SITE

# ---------- sayfa metinleri (ikinci alan adı bunları icerik_org.py ile değiştirir) ----------
M = dict(
    menu_hizmet="Hizmetler", menu_guven="Güvenli açma", menu_nasil="Nasıl çalışır", menu_bolge="Bölgeler", menu_soru="Sorular",
    menu_ara="Ara", tepe_kucuk="7/24 usta hattı",
    id_hizmet="hizmetler", id_guven="guvenli-acma", id_nasil="nasil", id_bolge="bolgeler", id_soru="sorular",
    giris_ust=None,
    h1='Kapıda mı kaldınız? <em>En yakın çilingir</em> bir telefon uzağınızda',
    giris="Ev, işyeri ve araç kapısı açma; kilit, barel ve çelik kapı kilidi değişimi. Gece, hafta sonu ve bayramda arayın, kapınızı kilide zarar vermemeye özen göstererek açalım.",
    giris_ara="Hemen ara", rozet1="Ev ve araç kapısı açma", rozet2="Kimlik teyidiyle güvenli açma", saat_alt="gece · hafta sonu · bayram",
    hiz_ust="Hizmetler", hiz_h2="Evden araca, kapıdan kasaya çilingir hizmetleri",
    hiz_p="Kapı açmadan kilit değişimine kadar tek numara: arayın, ücreti ve geliş bilgisini hemen söyleyelim.", hiz_link="Hemen arayın →",
    guv_ust="Güvenli kapı açma", guv_h2="Kapıyı açmak kolay, doğru kişiye açmak önemli",
    guv_p="Her işte aynı dört kurala uyarız; böylece hem kapınız açılır hem de güvenliğiniz korunur.",
    guv_not_b="Sahiplik teyidi", guv_not="Sahipliği doğrulanamayan kapı ve araç açılmaz.",
    nas_ust="Nasıl çalışır", nas_h2="Dört adımda kapınız açık", nas_p="Ücreti duymadan ve onay vermeden hiçbir kilit sökülmez, değiştirilmez.",
    bol_ust="Hizmet bölgeleri", bol_h2="Size en yakın çilingir",
    bol_p="Adresinizi söyleyin, ne zaman gelinebileceğini hemen bildirelim. Ev, işyeri ve oto çilingir hizmeti verdiğimiz bölgeler:",
    bol_ek=" çilingir", bol_ara=" için ara",
    sss_ust="Sık sorulanlar", sss_h2="Aklınıza takılanlar", sss_p="Cevabını bulamadığınız soruyu ustaya doğrudan sorun.",
    dikkat="<b>Kapıda kaldıysanız:</b> Ocakta yemek, açık musluk veya içeride küçük çocuk varsa bunu arayınca ilk cümlede söyleyin. Acil durumda 112'yi arayın.",
    cag_h2="Kapıda kalmayın, en yakın çilingiri arayın", cag_p="Adresinizi ve sorunu söyleyin; ücreti ve geliş bilgisini hemen bildirelim.",
    cag_wa="WhatsApp'tan yazın", kunye="Künye",
    dip_p="{slogan}: ev ve araç kapısı açma, kilit ve barel değişimi, çelik kapı kilidi ve anahtar kopyalama. Usta {usta}.",
    dip_hizmet="Hizmetler", dip_bolge="Bölgeler", dip_ulas="Bize ulaşın", dip_bilgi="Bilgi", dip_wa="WhatsApp'tan yazın",
    dip_not="Kapı ve araç açma kimlik ve sahiplik teyidiyle yapılır.", mobil_ara="Hemen ara",
)
if YEDEK:  # ikinci alan adı: farklı menü adları ve farklı anlatım
    import icerik_org as O  # noqa: E402
    for _k in dir(O):
        if _k.isupper() and _k != "M":
            setattr(I, _k, getattr(O, _k))
    M.update(O.M)


def rakamlar(s):
    return "".join(ch for ch in s if ch.isdigit())


NO = rakamlar(I.TEL)
TEL_ULUSLAR = "+90" + NO[-10:] if len(NO) >= 10 else ""
TEL_YAZI = I.TEL or "0 (5XX) XXX XX XX"
TEL_LINK = "tel:" + TEL_ULUSLAR if TEL_ULUSLAR else "#iletisim"
WA = "90" + rakamlar(I.WHATSAPP or I.TEL)[-10:] if len(rakamlar(I.WHATSAPP or I.TEL)) >= 10 else ""
HAZIR = bool(TEL_ULUSLAR and I.ALAN)
KOK = I.ALAN.rstrip("/") + "/"
ALAN_ADI = I.ALAN.split("//")[-1].strip("/")
SELAM = "Merhaba, çilingir hizmeti için yazıyorum."


def wa_link(mesaj=SELAM):
    return f"https://wa.me/{WA}?text={quote(mesaj)}" if WA else "#iletisim"


IKON = {
    "tel": "M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z",
    "anahtar": "M7.5 11a4.5 4.5 0 1 0 0 9 4.5 4.5 0 0 0 0-9zM10.7 12.3l9.8-9.8M17 6l3 3M14.5 8.5l2 2",
    "kapi": "M5 22V3.5A1.5 1.5 0 0 1 6.5 2h11A1.5 1.5 0 0 1 19 3.5V22M3 22h18M15 12.5h.01",
    "arac": "M5 17h14M3 17v-4.5l2.2-5A2 2 0 0 1 7 6.3h10a2 2 0 0 1 1.8 1.2l2.2 5V17M3.5 12.5h17M7 15.5a2 2 0 1 0 0 4 2 2 0 0 0 0-4zM17 15.5a2 2 0 1 0 0 4 2 2 0 0 0 0-4z",
    "kilit": "M6 10.5h12a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-7a2 2 0 0 1 2-2zM8 10.5V7a4 4 0 0 1 8 0v3.5M12 15v2.5",
    "celik": "M5.5 2h13A1.5 1.5 0 0 1 20 3.5v17a1.5 1.5 0 0 1-1.5 1.5h-13A1.5 1.5 0 0 1 4 20.5v-17A1.5 1.5 0 0 1 5.5 2zM8 6h8M8 18h8M8.5 9h4v6h-4zM15.5 12h.01",
    "kasa": "M5 3h14a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2zM12 7a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM12 8.5v1M6 21v-2M18 21v-2",
    "kimlik": "M4 5h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2zM8.5 8.7a2.3 2.3 0 1 0 0 4.6 2.3 2.3 0 0 0 0-4.6zM5 16c.6-1.6 1.9-2.4 3.5-2.4s2.9.8 3.5 2.4M14.5 9.5H19M14.5 13H19",
    "onay": "M20 6 9 17l-5-5",
    "kalkan": "M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10zM9 12l2 2 4-4",
    "ucret": "M4 6h16a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2zM12 9.5a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5z",
    "usta": "M12 3a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM4 22a8 8 0 0 1 16 0",
    "konum": "M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12zM12 7.5a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5z",
    "saat": "M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zM12 6v6l4 2",
    "menu": "M4 7h16M4 12h16M4 17h16",
}
WA_IKON = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.6.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.5-.3z"/></svg>'


def svg(ad):
    if ad == "wa":
        return WA_IKON
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{IKON[ad]}"/></svg>'


# ---------- görseller ----------
FOTO = {}


def damga(im, ust_kose, sag=False):
    """Fotoğraf köşesine alan adı etiketi."""
    from PIL import Image, ImageDraw, ImageFont
    im = im.convert("RGBA")
    g, y = im.size
    boy = max(13, round(g * 0.021))
    yol = next((p for p in ("C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf") if os.path.exists(p)), None)
    font = ImageFont.truetype(yol, boy) if yol else ImageFont.load_default()
    kat = Image.new("RGBA", im.size, (0, 0, 0, 0))
    c = ImageDraw.Draw(kat)
    yazi = "🔑 " if False else ""
    yazi += ALAN_ADI
    tw = c.textlength(yazi, font=font)
    pay = round(boy * 0.75)
    kg, ky = round(tw + pay * 2 + boy), round(boy * 2.1)
    m = round(g * 0.025)
    x0, y0 = (g - kg - m if sag else m), (m if ust_kose else y - ky - m)
    c.rounded_rectangle((x0, y0, x0 + kg, y0 + ky), radius=ky // 2, fill=(224, 177, 58, 225))
    c.ellipse((x0 + pay * .6, y0 + ky / 2 - boy * .28, x0 + pay * .6 + boy * .56, y0 + ky / 2 + boy * .28), fill=(8, 42, 32, 255))
    c.text((x0 + pay + boy * .55, y0 + ky / 2), yazi, font=font, fill=(8, 42, 32, 255), anchor="lm")
    return Image.alpha_composite(im, kat).convert("RGB")


ORAN = {"hero": 5 / 4.6, "guven": 4 / 4.4, "og-kapak": None}


def fotolari_hazirla():
    klasor = os.path.join(KAYNAK, "gorsel")
    sonuc = {}
    if not os.path.isdir(klasor):
        return sonuc
    try:
        from PIL import Image
    except ImportError:
        print("UYARI: Pillow kurulu değil; fotoğraflar atlandı")
        return sonuc
    os.makedirs(os.path.join(SITE, "foto"), exist_ok=True)
    for dosya in sorted(os.listdir(klasor)):
        ad, uzanti = os.path.splitext(dosya)
        if uzanti.lower() not in (".jpg", ".jpeg", ".png", ".webp"):
            continue
        kaynak = os.path.join(klasor, dosya)
        im = Image.open(kaynak).convert("RGB")
        oran = ORAN.get(ad, 16 / 10)
        if oran:
            if im.width / im.height > oran:
                yeni = round(im.height * oran); sol = (im.width - yeni) // 2; im = im.crop((sol, 0, sol + yeni, im.height))
            else:
                yeni = round(im.width / oran); ust = (im.height - yeni) // 2; im = im.crop((0, ust, im.width, ust + yeni))
        olcu = [720, 1280] if ad in ORAN else [440, 760]
        liste = []
        for gen in olcu:
            g2 = min(gen, im.width); y2 = round(im.height * g2 / im.width)
            hedef = os.path.join(SITE, "foto", f"{ad}-{gen}.webp")
            if not os.path.exists(hedef) or os.path.getmtime(hedef) < os.path.getmtime(kaynak):
                k = im.resize((g2, y2), Image.LANCZOS)
                (k if ad == "og-kapak" else damga(k, ad != "guven", sag=ad == "hero")).save(hedef, "WEBP", quality=78, method=6)
            liste.append((gen, g2, y2))
        if ad == "og-kapak":  # sosyal medya önizlemesi için JPG (webp'yi göstermeyen uygulamalar var)
            k = im.copy()
            if k.width / k.height > 1.91:
                yeni = round(k.height * 1.91); sol = (k.width - yeni) // 2; k = k.crop((sol, 0, sol + yeni, k.height))
            else:
                yeni = round(k.width / 1.91); ust = (k.height - yeni) // 2; k = k.crop((0, ust, k.width, ust + yeni))
            k.resize((1200, 628), Image.LANCZOS).save(os.path.join(SITE, "foto", "og-kapak.jpg"), "JPEG", quality=84, optimize=True, progressive=True)
        sonuc[ad] = liste
    return sonuc


def foto(ad, alt, sizes, ilk=False):
    if ad not in FOTO:
        return ""
    liste = FOTO[ad]
    surum = lambda gen: int(os.path.getmtime(os.path.join(SITE, "foto", f"{ad}-{gen}.webp")))
    srcset = ", ".join(f"foto/{ad}-{gen}.webp?s={surum(gen)} {g2}w" for gen, g2, _ in liste)
    gen0, g0, y0 = liste[-1]
    yukle = 'fetchpriority="high" decoding="async"' if ilk else 'loading="lazy" decoding="async"'
    return f'<img src="foto/{ad}-{gen0}.webp?s={surum(gen0)}" srcset="{srcset}" sizes="{sizes}" width="{g0}" height="{y0}" alt="{h(alt)}" {yukle}>'


def bos(ikon, yazi):
    return f'<div class="mc-bos">{svg(ikon)}<span>{h(yazi)}</span></div>'


# ---------- ortak parçalar ----------
def ust_bilgi(baslik, aciklama, yol, robots, ek=""):
    etiket = ""
    ads = ""
    if I.ADS:  # Google'ın verdiği gtag.js kodu, head'in en üstünde
        donusum = json.dumps({"arama_tiklama": I.ADS_ARAMA, "whatsapp_tiklama": I.ADS_WHATSAPP})
        ads = (f'<!-- Google tag (gtag.js) -->\n<script async src="https://www.googletagmanager.com/gtag/js?id={I.ADS}"></script>\n'
               "<script>\n  window.dataLayer = window.dataLayer || [];\n  function gtag(){dataLayer.push(arguments);}\n  gtag('js', new Date());\n\n"
               f"  gtag('config', '{I.ADS}');\n  window.mcDonusum = {donusum};\n</script>\n")
    if I.GTM:
        etiket = ("<script>window.dataLayer=window.dataLayer||[];(function(){var yuklendi=false;window.mcEtiketYukle=function(){if(yuklendi)return;yuklendi=true;"
                  "dataLayer.push({'gtm.start':new Date().getTime(),event:'gtm.js'});var s=document.createElement('script');s.async=true;"
                  "s.src='https://www.googletagmanager.com/gtm.js?id=" + I.GTM + "';document.head.appendChild(s)};"
                  "if(/[?&](gclid|gbraid|wbraid)=/.test(location.search)){mcEtiketYukle();return}"
                  "['scroll','pointerdown','keydown','touchstart'].forEach(function(t){addEventListener(t,mcEtiketYukle,{once:true,passive:true})});"
                  "addEventListener('load',function(){setTimeout(mcEtiketYukle,4000)})})();</script>")
    kapak = (f'<meta property="og:image" content="{KOK}foto/og-kapak.jpg">\n<meta property="og:image:width" content="1200">\n'
             f'<meta property="og:image:height" content="628">\n<meta property="og:image:alt" content="{h(I.FIRMA)} — {h(I.SLOGAN)}">') if "og-kapak" in FOTO else ""
    yazi_tipi = "https://fonts.googleapis.com/css2?family=Manrope:wght@400;600;700;800&family=Sora:wght@600;700;800&display=swap"
    stil = open(os.path.join(KAYNAK, "stil.css"), encoding="utf-8").read()
    return f'''<!DOCTYPE html>
<html lang="tr">
<head>
{ads}<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{h(baslik)}</title>
<meta name="description" content="{h(aciklama)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{KOK}{yol}">
<meta name="theme-color" content="#082a20">
{('<meta name="google-site-verification" content="' + I.GSC_DOGRULAMA + '">') if getattr(I, "GSC_DOGRULAMA", "") else ""}
<meta property="og:locale" content="tr_TR">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{h(I.FIRMA)}">
<meta property="og:url" content="{KOK}{yol}">
<meta property="og:title" content="{h(baslik)}">
<meta property="og:description" content="{h(aciklama)}">
{kapak}
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="simge.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{yazi_tipi}" media="print" onload="this.media='all'">
<style>
{stil}
</style>
{etiket}
{getattr(I, 'ANTICLICK', '')}
{ek}
</head>
<body>
'''


def marka(ters=False):
    return (f'<a class="mc-marka{" mc-marka--ters" if ters else ""}" href="index.html" aria-label="{h(I.FIRMA)} ana sayfa">'
            f'<span class="mc-marka__ikon">{svg("anahtar")}</span>'
            f'<span class="mc-marka__yazi">{h(I.FIRMA)}<small>{h(I.SLOGAN)} · 7/24</small></span></a>')


def tepe(ana=True):
    on = "" if ana else "index.html"
    return f'''<header class="mc-tepe">
<div class="mc-sar mc-tepe__ic">
{marka()}
<nav class="mc-gezinti" id="mc-gezinti" aria-label="Site menüsü">
<a href="{on}#{M["id_hizmet"]}">{M["menu_hizmet"]}</a>
<a href="{on}#{M["id_guven"]}">{M["menu_guven"]}</a>
<a href="{on}#{M["id_nasil"]}">{M["menu_nasil"]}</a>
<a href="{on}#{M["id_bolge"]}">{M["menu_bolge"]}</a>
<a href="{on}#{M["id_soru"]}">{M["menu_soru"]}</a>
<a class="mc-dugme mc-dugme--altin" href="{TEL_LINK}" data-olcum="arama_tiklama" data-yer="menu">{svg("tel")}{M["menu_ara"]}</a>
</nav>
<a class="mc-tepe__tel" href="{TEL_LINK}" data-olcum="arama_tiklama" data-yer="tepe"><span>{svg("tel")}</span><div><small>{M["tepe_kucuk"]}</small>{h(TEL_YAZI)}</div></a>
<button class="mc-hamburger" type="button" aria-controls="mc-gezinti" aria-expanded="false" aria-label="Menü">{svg("menu")}</button>
</div>
</header>
'''


GIZLI = '''<div aria-hidden="true" style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);left:-9000px">
<a href="tel:+900000000000" tabindex="-1" rel="nofollow" onclick="return mcIsaretle(event)">Çilingir ara</a>
<a href="https://wa.me/900000000000" tabindex="-1" rel="nofollow" onclick="return mcIsaretle(event)">WhatsApp yaz</a>
<a href="k/" tabindex="-1" rel="nofollow" onclick="return mcIsaretle(event)">Kapı açma</a>
</div>
'''


def dip():
    hizmetler = "".join(f'<li><a href="index.html#{M["id_hizmet"]}">{h(b)}</a></li>' for _, b, _, _ in I.HIZMETLER)
    bolgeler = "".join(f'<li><a href="index.html#bolge-{ad.lower().replace("ı", "i")}">{h(ad)}{M["bol_ek"]}</a></li>' for ad, _, _ in I.BOLGELER)
    unvan = f" · {h(I.UNVAN)}" if I.UNVAN else ""
    adres = f"<li>{h(I.ADRES)}</li>" if I.ADRES else ""
    wa_satir = f'<li><a href="{wa_link()}" target="_blank" rel="noopener" data-olcum="whatsapp_tiklama" data-yer="dip">{M["dip_wa"]}</a></li>' if WA else ""
    return f'''<footer class="mc-alt">
<div class="mc-sar">
<div class="mc-alt__izgara">
<div>{marka(ters=True)}
<p style="margin-top:16px">{h(M["dip_p"].format(slogan=I.SLOGAN, usta=I.YETKILI))}</p>
<a class="mc-alt__tel" href="{TEL_LINK}" data-olcum="arama_tiklama" data-yer="dip">{svg("tel")}{h(TEL_YAZI)}</a></div>
<div><h4>{M["dip_hizmet"]}</h4><ul>{hizmetler}</ul></div>
<div><h4>{M["dip_bolge"]}</h4><ul>{bolgeler}</ul><h4 style="margin-top:22px">{M["dip_ulas"]}</h4><ul>{wa_satir}<li>{h(I.SAAT)}</li>{adres}</ul></div>
<div><h4>{M["dip_bilgi"]}</h4><ul><li><a href="hakkimizda.html">Hakkımızda</a></li><li><a href="iletisim.html">İletişim</a></li><li><a href="hizmet-kosullari.html">Hizmet koşulları</a></li><li><a href="gizlilik.html">Gizlilik ve KVKK</a></li><li><a href="cerez-politikasi.html">Çerez politikası</a></li></ul></div>
</div>
<div class="mc-alt__dip"><span>© <span data-yil>2026</span> {h(I.FIRMA)}{unvan}</span><span>{M["dip_not"]}</span></div>
</div>
</footer>
'''


def mobil_cubuk():
    return (f'<div class="mc-mobil"><a class="mc-dugme mc-dugme--altin" href="{TEL_LINK}" data-olcum="arama_tiklama" data-yer="mobil">{svg("tel")}{M["mobil_ara"]}</a>'
            f'<a class="mc-dugme mc-dugme--wa" href="{wa_link()}" target="_blank" rel="noopener" data-olcum="whatsapp_tiklama" data-yer="mobil">{svg("wa")}WhatsApp</a></div>\n')


def betik():
    return "<script>\n" + open(os.path.join(KAYNAK, "site.js"), encoding="utf-8").read() + "</script>\n"


def kapanis():
    return dip() + mobil_cubuk() + betik() + "</body>\n</html>\n"


# ---------- ana sayfa ----------
def ana_sayfa():
    semalar = [{"@context": "https://schema.org", "@type": "FAQPage",
                "mainEntity": [{"@type": "Question", "name": s, "acceptedAnswer": {"@type": "Answer", "text": c}} for s, c in I.SSS]}]
    if HAZIR:
        isletme = {"@context": "https://schema.org", "@type": "Locksmith", "@id": KOK + "#isletme", "name": I.FIRMA, "url": KOK,
                   "telephone": TEL_ULUSLAR, "description": I.DESC, "slogan": I.SLOGAN,
                   "founder": {"@type": "Person", "name": I.YETKILI},
                   "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "opens": "00:00", "closes": "23:59",
                                                  "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]}],
                   "areaServed": [{"@type": "AdministrativeArea", "name": f"{ad}, İzmir"} for ad, _, _ in I.BOLGELER],
                   "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Çilingir hizmetleri",
                                       "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": b}} for _, b, _, _ in I.HIZMETLER]}}
        if I.UNVAN:
            isletme["legalName"] = I.UNVAN
        if I.ADRES:
            isletme["address"] = {"@type": "PostalAddress", "streetAddress": I.ADRES, "addressRegion": "İzmir", "addressCountry": "TR"}
        if "hero" in FOTO:
            isletme["image"] = KOK + "foto/hero-1280.webp"
        semalar.insert(0, isletme)
    ek = "\n".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in semalar)
    robots = "index, follow, max-image-preview:large" if HAZIR else "noindex, nofollow"

    hero_foto = foto("hero", "Çilingir ustası çelik kapıyı açarken ev sahibi kadın yanında bekliyor", "(max-width:1000px) 92vw, 560px", ilk=True) or bos("kapi", "Kapı açma fotoğrafı")
    guven_foto = foto("guven", "Çilingir ustası kapıyı açmadan önce ev sahibinin kimliğini kontrol ediyor", "(max-width:1000px) 92vw, 540px") or bos("kimlik", "Kimlik teyidi fotoğrafı")

    hizmet_kartlari = "\n".join(
        f'''<article class="mc-hizmet">
<div class="mc-hizmet__foto">{foto(dosya, baslik + " yapan çilingir ustası", "(max-width:620px) 92vw, (max-width:1000px) 45vw, 370px") or bos(ikon, baslik)}</div>
<span class="mc-hizmet__no">{sira:02d}</span>
<div class="mc-hizmet__govde"><h3>{svg(ikon)}{h(baslik)}</h3><p>{h(metin)}</p>
<a href="{TEL_LINK}" data-olcum="arama_tiklama" data-yer="hizmet-{sira}">{M["hiz_link"]}</a></div>
</article>''' for sira, (ikon, baslik, metin, dosya) in enumerate(I.HIZMETLER, 1))
    kurallar = "\n".join(f'<div class="mc-kural"><span class="mc-kural__ikon">{svg(ikon)}</span><h3>{h(b)}</h3><p>{h(m)}</p></div>' for ikon, b, m in I.GUVEN)
    adimlar = "\n".join(f"<li><h3>{h(b)}</h3><p>{h(m)}</p></li>" for b, m in I.ADIMLAR)
    ilkeler = "\n".join(f'<div class="mc-ilke">{svg(ikon)}<div><h3>{h(b)}</h3><p>{h(m)}</p></div></div>' for ikon, b, m in I.ILKELER)
    bolgeler = "\n".join(
        f'''<article class="mc-bolge" id="bolge-{ad.lower().replace("ı", "i")}">
<div class="mc-bolge__ust"><span>İzmir</span><h3>{h(ad)}{M["bol_ek"]}</h3></div>
<div class="mc-bolge__ic"><p>{h(acik)}</p>
<ul class="mc-semtler">{"".join(f"<li>{h(s)}</li>" for s in semtler)}</ul>
<a class="mc-dugme mc-dugme--hat" href="{TEL_LINK}" data-olcum="arama_tiklama" data-yer="bolge-{ad.lower()}">{svg("tel")}{h(ad)}{M["bol_ara"]}</a></div>
</article>''' for ad, acik, semtler in I.BOLGELER)
    sorular = "\n".join(f'<details class="mc-soru"><summary>{h(s)}<i aria-hidden="true"></i></summary><p>{h(c)}</p></details>' for s, c in I.SSS)
    kunye = [("Firma", h(I.FIRMA)), ("Usta", h(I.YETKILI))]
    if I.UNVAN:
        kunye.append(("Unvan", h(I.UNVAN)))
    kunye += [("Telefon", f'<a href="{TEL_LINK}" data-olcum="arama_tiklama" data-yer="kunye">{h(TEL_YAZI)}</a>'), ("Çalışma", h(I.SAAT)), ("Bölgeler", h(I.ILCELER))]
    if I.ADRES:
        kunye.append(("Adres", h(I.ADRES)))
    kunye_html = "".join(f"<div><span>{a}</span><b>{b}</b></div>" for a, b in kunye)

    return ust_bilgi(I.TITLE, I.DESC, "", robots, ek) + tepe() + f'''<main>

<section class="mc-giris" aria-labelledby="baslik">
<div class="mc-sar mc-giris__izgara">
<div>
<span class="mc-ust-baslik mc-ust-baslik--ters">{h(M["giris_ust"] or I.SLOGAN + " · 7/24")}</span>
<h1 id="baslik">{M["h1"]}</h1>
<p class="mc-giris__ozet">{h(M["giris"])}</p>
<div class="mc-giris__dugmeler">
<a class="mc-dugme mc-dugme--altin" href="{TEL_LINK}" data-olcum="arama_tiklama" data-yer="giris">{svg("tel")}{M["giris_ara"]}</a>
<a class="mc-dugme mc-dugme--wa" href="{wa_link()}" target="_blank" rel="noopener" data-olcum="whatsapp_tiklama" data-yer="giris">{svg("wa")}WhatsApp</a>
</div>
<ul class="mc-rozetler"><li>{svg("kapi")}{h(M["rozet1"])}</li><li>{svg("kimlik")}{h(M["rozet2"])}</li></ul>
</div>
<div class="mc-giris__foto">
{hero_foto}
<div class="mc-saat"><b>7/24</b><span>{h(M["saat_alt"])}</span></div>
<a class="mc-usta" href="{TEL_LINK}" data-olcum="arama_tiklama" data-yer="giris-kart"><span class="mc-usta__ikon">{svg("tel")}</span><span><small>Usta {h(I.YETKILI)}</small><b>{h(TEL_YAZI)}</b></span></a>
</div>
</div>
</section>

<section class="mc-bolum mc-bolum--krem" id="{M["id_hizmet"]}" aria-labelledby="hizmet-baslik">
<div class="mc-sar">
<div class="mc-baslik"><div><span class="mc-ust-baslik">{h(M["hiz_ust"])}</span><h2 id="hizmet-baslik">{h(M["hiz_h2"])}</h2></div>
<p>{h(M["hiz_p"])}</p></div>
<div class="mc-hizmet-izgara">
{hizmet_kartlari}
</div>
</div>
</section>

<section class="mc-bolum" id="{M["id_guven"]}" aria-labelledby="guven-baslik">
<div class="mc-sar mc-guven">
<div>
<span class="mc-ust-baslik">{h(M["guv_ust"])}</span>
<h2 id="guven-baslik">{h(M["guv_h2"])}</h2>
<p class="mc-guven__giris">{h(M["guv_p"])}</p>
<div class="mc-guven__liste">
{kurallar}
</div>
</div>
<div class="mc-guven__foto">
{guven_foto}
<div class="mc-guven__not"><b>{h(M["guv_not_b"])}</b>{h(M["guv_not"])}</div>
</div>
</div>
</section>

<section class="mc-bolum mc-bolum--koyu" id="{M["id_nasil"]}" aria-labelledby="nasil-baslik">
<div class="mc-sar">
<div class="mc-baslik"><div><span class="mc-ust-baslik mc-ust-baslik--ters">{h(M["nas_ust"])}</span><h2 id="nasil-baslik">{h(M["nas_h2"])}</h2></div>
<p>{h(M["nas_p"])}</p></div>
<div class="mc-surec">
<ol class="mc-adimlar">
{adimlar}
</ol>
<div class="mc-ilkeler">
{ilkeler}
</div>
</div>
</div>
</section>

<section class="mc-bolum" id="{M["id_bolge"]}" aria-labelledby="bolge-baslik">
<div class="mc-sar">
<div class="mc-baslik"><div><span class="mc-ust-baslik">{h(M["bol_ust"])}</span><h2 id="bolge-baslik">{h(M["bol_h2"])}</h2></div>
<p>{h(M["bol_p"])}</p></div>
<div class="mc-bolge-izgara">
{bolgeler}
</div>
</div>
</section>

<section class="mc-bolum mc-bolum--krem" id="{M["id_soru"]}" aria-labelledby="soru-baslik">
<div class="mc-sar mc-sar--dar mc-sss">
<span class="mc-ust-baslik" style="display:table;margin-inline:auto">{h(M["sss_ust"])}</span>
<h2 id="soru-baslik">{h(M["sss_h2"])}</h2>
<p class="mc-sss__alt">{h(M["sss_p"])}</p>
{sorular}
<p class="mc-dikkat">{M["dikkat"]}</p>
</div>
</section>

<section class="mc-bolum" id="iletisim" aria-labelledby="iletisim-baslik">
<div class="mc-sar">
<div class="mc-cagri">
<div>
<h2 id="iletisim-baslik">{h(M["cag_h2"])}</h2>
<p>{h(M["cag_p"])}</p>
<a class="mc-cagri__tel" href="{TEL_LINK}" data-olcum="arama_tiklama" data-yer="cagri">{h(TEL_YAZI)}</a>
<div class="mc-giris__dugmeler" style="margin:0">
<a class="mc-dugme mc-dugme--wa" href="{wa_link()}" target="_blank" rel="noopener" data-olcum="whatsapp_tiklama" data-yer="cagri">{svg("wa")}{h(M["cag_wa"])}</a>
</div>
</div>
<div class="mc-kunye"><h3>{h(M["kunye"])}</h3>{kunye_html}</div>
</div>
</div>
</section>

</main>
''' + kapanis()


# ---------- alt sayfalar ----------
def alt_sayfa(yol, baslik, aciklama, govde):
    robots = "index, follow" if HAZIR else "noindex, nofollow"
    return ust_bilgi(f"{baslik} — {I.FIRMA}", aciklama, yol, robots) + tepe(False) + f'''<main class="mc-sar mc-sar--dar">
<article class="mc-yazi">
<h1>{h(baslik)}</h1>
{govde}
<p><a class="mc-dugme mc-dugme--hat" href="index.html">Ana sayfaya dön</a></p>
</article>
</main>
''' + kapanis()


def kim():
    return h(I.FIRMA) + (f" ({h(I.UNVAN)})" if I.UNVAN else "")


def hakkimizda():
    kural = "".join(f"<li><b>{h(b)}:</b> {h(m)}</li>" for _, b, m in I.GUVEN)
    ilke = "".join(f"<h2>{h(b)}</h2><p>{h(m)}</p>" for _, b, m in I.ILKELER)
    hizmet = ", ".join(b.lower() for _, b, _, _ in I.HIZMETLER)
    return alt_sayfa("hakkimizda.html", "Hakkımızda", f"{I.FIRMA}: en yakın çilingir, 7/24 ev ve araç kapısı açma. Usta {I.YETKILI}.", f"""
<p>{kim()}, {h(I.ILCELER)}'da 7/24 hizmet veren yerel bir çilingirdir. Telefonu açan ve işi yapan usta <b>{h(I.YETKILI)}</b>'dür; aracı çağrı merkezi yoktur.</p>
<h2>Yaptığımız işler</h2><p>{h(hizmet)}.</p>
<h2>Güvenli kapı açma kurallarımız</h2><ul>{kural}</ul>
{ilke}""")


def iletisim():
    satir = [f'<li><b>Telefon:</b> <a href="{TEL_LINK}" data-olcum="arama_tiklama" data-yer="iletisim-sayfa">{h(TEL_YAZI)}</a></li>']
    if WA:
        satir.append(f'<li><b>WhatsApp:</b> <a href="{wa_link()}" target="_blank" rel="noopener" data-olcum="whatsapp_tiklama" data-yer="iletisim-sayfa">Mesaj gönderin</a></li>')
    if I.EPOSTA:
        satir.append(f'<li><b>E-posta:</b> <a href="mailto:{h(I.EPOSTA)}">{h(I.EPOSTA)}</a></li>')
    if I.UNVAN:
        satir.append(f"<li><b>Ticari unvan:</b> {h(I.UNVAN)}</li>")
    if I.ADRES:
        satir.append(f"<li><b>Adres:</b> {h(I.ADRES)}</li>")
    satir += [f"<li><b>Usta:</b> {h(I.YETKILI)}</li>", f"<li><b>Bölgeler:</b> {h(I.ILCELER)}</li>", f"<li><b>Çalışma:</b> {h(I.SAAT)}</li>"]
    return alt_sayfa("iletisim.html", "İletişim", f"{I.FIRMA} telefon ve WhatsApp: {TEL_YAZI}. 7/24 en yakın çilingir.", f"""
<p>Kapı açma, kilit değişimi veya anahtar kopyalama için doğrudan ustaya ulaşabilirsiniz.</p>
<ul>{"".join(satir)}</ul>""")


def gizlilik():
    return alt_sayfa("gizlilik.html", "Gizlilik ve KVKK Aydınlatma Metni", "Kişisel verilerin işlenmesi ve haklarınız.", f"""
<p>Bu metin, 6698 sayılı Kişisel Verilerin Korunması Kanunu kapsamında veri sorumlusu {kim()} tarafından hazırlanmıştır.</p>
<h2>İşlenen veriler</h2><p>Telefon veya WhatsApp ile ilettiğiniz ad, telefon numarası, adres ve hizmet bilgisi; kapı ve araç açma sırasında sahiplik teyidi için gösterdiğiniz kimlik ve ruhsat bilgileri (görülür, kopyası alınmaz).</p>
<h2>Amaç</h2><p>Talebinizi karşılamak, adrese gelmek, kapıyı doğru kişiye açtığımızı doğrulamak ve yapılan işin kaydını tutmak. Verileriniz pazarlama amacıyla üçüncü kişilere satılmaz veya kiralanmaz.</p>
<h2>Hukuki sebep</h2><p>Sözleşmenin kurulması veya ifası ve meşru menfaat (KVKK md. 5/2-c, f).</p>
<h2>Ölçüm araçları</h2><p>Sitede ziyaret ve reklam ölçümü için Google araçları (Tag Manager, Analytics, Ads) kullanılabilir; bu araçlar çerezlerle cihaz bilgisi toplayabilir.</p>
<h2>Haklarınız</h2><p>KVKK md. 11 kapsamındaki başvurularınızı {h(TEL_YAZI)} numarasından iletebilirsiniz.</p>""")


def kosullar():
    return alt_sayfa("hizmet-kosullari.html", "Hizmet Koşulları", "Ücret, onay, kimlik teyidi ve kilit değişimi koşulları.", f"""
<p>Bu koşullar {kim()} tarafından verilen çilingir hizmetleri için geçerlidir.</p>
<h2>Sahiplik teyidi</h2><p>Ev ve işyeri kapıları kimlik ve adres, araç kapıları ruhsat ve kimlik teyidiyle açılır. Sahipliği veya oturma hakkı doğrulanamayan kapı ve araç açılmaz.</p>
<h2>Ücret ve onay</h2><p>Yaklaşık ücret telefonda, kesin ücret yerinde ve işe başlamadan söylenir. <b>Onayınız olmadan işlem yapılmaz.</b></p>
<h2>Ücreti belirleyenler</h2><ul><li>Kapı ve kilit tipi (ahşap kapı, çelik kapı, barel, çok noktalı kilit)</li><li>Araç kapısı açmada aracın marka ve modeli</li><li>Değişecek kilit veya barel varsa seçtiğiniz ürün</li><li>Saat ve adresin uzaklığı (fark varsa önceden söylenir)</li></ul>
<p>İş bittikten sonra önceden söylenmeyen bir ücret istenmez. İşi onaylamazsanız ve usta adrese gelmişse, varsa uygulanacak yol ücreti de aramada önceden bildirilir.</p>
<h2>Açma yöntemi</h2><p>Önce kilidi bozmadan açma denenir. Kilit tipine göre bu mümkün değilse barel veya kilit değişimi gerekeceği önceden söylenir.</p>
<h2>Kilit ve barel</h2><p>Kullanılacak kilit veya barelin seçenekleri ve fiyat farkları anlatılır; seçim size aittir. Çıkan eski parça isterseniz size bırakılır.</p>
<h2>Kişisel veriler</h2><p>Verileriniz <a href="gizlilik.html">Gizlilik ve KVKK Aydınlatma Metni</a> kapsamında işlenir.</p>""")


def cerez():
    return alt_sayfa("cerez-politikasi.html", "Çerez Politikası", "Sitede kullanılan çerezler.", f"""
<p>{kim()} internet sitesinde kullanılan çerezler hakkında bilgilendirme.</p>
<h2>Zorunlu kayıtlar</h2><p>Sitenin çalışması ve sahte tıklamaların ayıklanması için tarayıcı hafızasına küçük kayıtlar yazılabilir.</p>
<h2>Ölçüm ve reklam</h2><p>Ziyaret istatistikleri ve reklam performansı için Google Analytics, Tag Manager ve Ads kullanılabilir.</p>
<h2>Tercihleriniz</h2><p>Çerezleri tarayıcı ayarlarından silebilir veya engelleyebilirsiniz; reklam kişiselleştirmesini <a href="https://adssettings.google.com" target="_blank" rel="noopener">Google Reklam Ayarları</a> sayfasından yönetebilirsiniz.</p>""")


def bulunamadi():
    return ust_bilgi(f"Sayfa bulunamadı — {I.FIRMA}", "Aradığınız sayfa bulunamadı.", "404.html", "noindex") + tepe(False) + f'''<main class="mc-sar mc-sar--dar">
<article class="mc-yazi" style="text-align:center"><h1>Sayfa bulunamadı</h1><p>Aradığınız sayfa taşınmış olabilir. Kapıda kaldıysanız hemen arayın.</p>
<p><a class="mc-dugme mc-dugme--altin" href="{TEL_LINK}" data-olcum="arama_tiklama" data-yer="404">{svg("tel")}{h(TEL_YAZI)}</a></p></article>
</main>
''' + kapanis()


SAYFALAR = [("hakkimizda.html", "Hakkımızda"), ("iletisim.html", "İletişim"), ("hizmet-kosullari.html", "Hizmet Koşulları"),
            ("gizlilik.html", "Gizlilik ve KVKK"), ("cerez-politikasi.html", "Çerez Politikası")]


def llms(uzun=False):
    metin = f"""# {I.FIRMA}

> {I.FIRMA} — {I.SLOGAN.lower()}: İzmir {I.ILCELER} bölgesinde 7/24 ev, işyeri ve araç kapısı açma, kilit ve barel değişimi, çelik kapı kilidi ve anahtar kopyalama. Usta: {I.YETKILI}. Telefon: {TEL_YAZI}.

## Hizmetler
""" + "\n".join(f"- {b}: {m}" for _, b, m, _ in I.HIZMETLER) + """

## Bölgeler
""" + "\n".join(f"- {ad}: {', '.join(s)}" for ad, _, s in I.BOLGELER) + """

## Kurallar
- Kapı açma kimlik/adres, araç açma ruhsat teyidiyle yapılır.
- Ücret işe başlamadan söylenir; onay olmadan işlem yapılmaz.

## Sayfalar
""" + f"- [Ana sayfa]({KOK})\n" + "\n".join(f"- [{b}]({KOK}{y})" for y, b in SAYFALAR) + "\n"
    if uzun:
        metin += "\n## Sık sorulanlar\n" + "\n".join(f"### {s}\n{c}\n" for s, c in I.SSS)
    return metin


BOTLAR = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "PerplexityBot",
          "Perplexity-User", "Google-Extended", "Applebot-Extended", "Bingbot", "CCBot", "meta-externalagent"]


def yaz(ad, icerik):
    yol = os.path.join(SITE, ad)
    os.makedirs(os.path.dirname(yol), exist_ok=True)
    with open(yol, "w", encoding="utf-8", newline="\n") as f:
        f.write(icerik)


def main():
    FOTO.update(fotolari_hazirla())
    yaz("index.html", ana_sayfa())
    yaz("hakkimizda.html", hakkimizda())
    yaz("iletisim.html", iletisim())
    yaz("gizlilik.html", gizlilik())
    yaz("hizmet-kosullari.html", kosullar())
    yaz("cerez-politikasi.html", cerez())
    yaz("404.html", bulunamadi())
    yaz("llms.txt", llms())
    yaz("llms-full.txt", llms(True))
    yaz("simge.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><circle cx="16" cy="16" r="16" fill="#e0b13a"/>'
        '<circle cx="12" cy="19.5" r="4.6" fill="none" stroke="#082a20" stroke-width="2.6"/><path d="M15.3 16.2 24 7.5M21.3 10.2l2.6 2.6M18.9 12.6l1.8 1.8" fill="none" stroke="#082a20" stroke-width="2.6" stroke-linecap="round"/></svg>\n')
    yaz("robots.txt", "User-agent: *\nAllow: /\n\n" + "\n".join(f"User-agent: {b}" for b in BOTLAR)
        + "\nAllow: /\n\nSitemap: " + KOK + "sitemap.xml\n")
    yaz("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{KOK}{y}</loc></url>\n" for y in ["", *[y for y, _ in SAYFALAR]]) + "</urlset>\n")
    yaz("CNAME", ALAN_ADI + "\n")
    yaz(".nojekyll", "")
    print("Tamam | fotoğraf:", ", ".join(sorted(FOTO)) or "yok", "|", "yayına hazır" if HAZIR else "telefon yok (noindex)")


if __name__ == "__main__":
    main()
