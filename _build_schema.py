"""Schreibt die JSON-LD-Blöcke (schema.org) in Startseite, Ring II, PhotoTag, SmartCharge 140, SmartCharge 65, Cable 240, Blink 'n' Bass und Gravur-Powerbank. Idempotent: ersetzt vorhandene Blöcke."""
import json, pathlib, re
B="https://eazygadgetz.de"
ORG={"@type":"Organization","@id":B+"/#org","name":"eazygadgetz","legalName":"GREENMNKY GmbH","url":B+"/","logo":B+"/img/logo.png",
     "email":"b2csupport@greenmnky.de","telephone":"+49 6021 4376840",
     "address":{"@type":"PostalAddress","streetAddress":"Lindigstraße 1","postalCode":"63801","addressLocality":"Kleinostheim","addressCountry":"DE"},
     "sameAs":["https://greenmnky.de"]}
SELLER={"@id":B+"/#org"}
SHIP={"@type":"OfferShippingDetails","shippingRate":{"@type":"MonetaryAmount","value":"3.30","currency":"EUR"},
      "shippingDestination":{"@type":"DefinedRegion","addressCountry":"DE"},
      "deliveryTime":{"@type":"ShippingDeliveryTime","handlingTime":{"@type":"QuantitativeValue","minValue":0,"maxValue":1,"unitCode":"DAY"},
                      "transitTime":{"@type":"QuantitativeValue","minValue":1,"maxValue":3,"unitCode":"DAY"}}}
RET={"@type":"MerchantReturnPolicy","applicableCountry":"DE","returnPolicyCategory":"https://schema.org/MerchantReturnFiniteReturnWindow",
     "merchantReturnDays":14,"returnMethod":"https://schema.org/ReturnByMail","returnFees":"https://schema.org/ReturnFeesCustomerResponsibility"}
def offer(url,price,avail="https://schema.org/InStock"):
    return {"@type":"Offer","url":url,"price":price,"priceCurrency":"EUR","availability":avail,
            "itemCondition":"https://schema.org/NewCondition","seller":SELLER,"shippingDetails":SHIP,"hasMerchantReturnPolicy":RET}
def crumbs(name,path):
    return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"eazygadgetz","item":B+"/"},{"@type":"ListItem","position":2,"name":name,"item":B+path}]}

pt=B+"/phototag/"
pt_desc="Bluetooth-Tracker mit Farb-E-Ink-Display: zeigt dein eigenes Foto und auf Knopfdruck deine Kontaktkarte. Wiederfinden über Apple „Wo ist?“ (ab iOS 14) oder Google Find Hub (ab Android 11), Signalton bis 90 dB, Knopfzelle CR2032 bis zu 10 Monate, Aluminium, IP65, 15 g."
# Ausverkaufte Farben (gleich halten mit OUT in phototag/index.html)
OUT_PT={}  # z. B. {"Orange":"https://schema.org/OutOfStock"}
VAR=[("Schwarz","WA.PT.B","6980145640009","var-black.webp"),("Rosé","WA.PT.RG","6980145640955","var-rose.webp"),("Orange","WA.PT.O","6980145640993","var-orange.webp")]
PG={"@context":"https://schema.org","@graph":[ORG,
  {"@type":"ProductGroup","@id":pt+"#product","name":"PhotoTag – Tracker mit Foto-Display für iPhone & Android","description":pt_desc,"url":pt,
   "brand":{"@type":"Brand","name":"PhotoTag"},"productGroupID":"WA.PT","variesBy":["https://schema.org/color"],
   "image":[pt+"img/var-black.webp",pt+"img/koffer-beagle.webp",pt+"img/foto-eink.webp",pt+"img/tag-hand.webp"],
   "hasVariant":[{"@type":"Product","name":f"PhotoTag {n}","description":f"PhotoTag in {n}. "+pt_desc,"sku":sku,"gtin13":ean,"color":n,"image":pt+"img/"+img,"offers":offer(pt,"29.99",OUT_PT.get(n,"https://schema.org/InStock"))} for n,sku,ean,img in VAR]},
  crumbs("PhotoTag","/phototag/")]}
r=B+"/ring-ii/"
r_desc="Bluetooth-Fernbedienung als Ring für GoPro, DJI und Insta360 sowie Smartphone: Foto auslösen, Video starten, Musik steuern, Kurzvideos wischen. Drei Modi, ca. 8 h Akku, magnetisches Laden, Silikonringe in S, M und L im Lieferumfang."
RG={"@context":"https://schema.org","@graph":[ORG,
  {"@type":"Product","@id":r+"#product","name":"OnCtrl Ring II – Fernbedienungs-Ring für Action Cam & Smartphone","description":r_desc,"url":r,
   "brand":{"@type":"Brand","name":"OnCtrl"},"sku":"WA.BRCR200","color":"Schwarz",
   "image":[r+"img/ring-blue.webp",r+"img/og.jpg",r+"img/modi.webp"],"offers":offer(r,"29.95")},
  crumbs("OnCtrl Ring II","/ring-ii/")]}
sc=B+"/smartcharge-140/"
SHIP0=dict(SHIP,shippingRate={"@type":"MonetaryAmount","value":"0.00","currency":"EUR"})
def offer_free(url,price):
    o=offer(url,price); o["shippingDetails"]=SHIP0; return o
sc_desc="140-W-GaN-Ladegerät mit 3× USB-C (PD 3.1, bis 140 W an C1) und 1× USB-A (30 W). Smart Display zeigt live die Gesamtleistung und die Leistung pro Anschluss, Taste wechselt die Ansicht. Klappbarer Eurostecker, 82,5 × 71,5 × 36 mm, 260 g. Lädt MacBook Pro, iPad, iPhone und Kopfhörer gleichzeitig."
cb_desc="USB-C-auf-USB-C-Ladekabel mit 240 W (USB PD 3.1 EPR), 1,5 m, Nylongeflecht, Aluminiumstecker und Display im Stecker, das Watt, Volt und Ampere live zeigt."
SC={"@context":"https://schema.org","@graph":[ORG,
  {"@type":"Product","@id":sc+"#product","name":"GREENMNKY SmartCharge 140 – 140W GaN USB-C Ladegerät mit Smart Display","description":sc_desc,"url":sc,
   "brand":{"@type":"Brand","name":"GREENMNKY"},"sku":"CHA.GWT.C140","gtin13":"4251772541970","mpn":"RCE-14005ACCCLEU","color":"Graphit",
   "image":[sc+"img/hero-ring.webp",sc+"img/angle.webp",sc+"img/ports.webp",sc+"img/back.webp"],"offers":offer_free(sc,"59.95"),
   "isRelatedTo":{"@id":sc+"#cable"}},
  {"@type":"Product","@id":sc+"#cable","name":"GREENMNKY SmartCharge Cable 240 – 240W USB-C Ladekabel mit Display, 1,5 m","description":cb_desc,"url":B+"/kabel-240/",
   "brand":{"@type":"Brand","name":"GREENMNKY"},"sku":"CHA.GWT.CC240","gtin13":"4251772542038","color":"Schwarz",
   "image":[sc+"img/cable-plugs.webp",sc+"img/cable-coil.webp"],"offers":offer(B+"/kabel-240/","24.95")},
  crumbs("SmartCharge 140","/smartcharge-140/")]}
s65=B+"/smartcharge-65/"
s65_desc="65-W-GaN-Ladegerät mit einem USB-C-Anschluss (Power Delivery: 5 V⎓3 A, 9 V⎓3 A, 15 V⎓3 A, 20 V⎓3,25 A) und Smart Display, das die aktuelle Ladeleistung zeigt. Eurostecker, 80 × 42,5 × 42,5 mm, 108 g. Lädt iPhone, iPad, MacBook Air und viele USB-C-Laptops."
S65={"@context":"https://schema.org","@graph":[ORG,
  {"@type":"Product","@id":s65+"#product","name":"GREENMNKY SmartCharge 65 – 65W GaN USB-C Ladegerät mit Smart Display","description":s65_desc,"url":s65,
   "brand":{"@type":"Brand","name":"GREENMNKY"},"sku":"CHA.GWT.C65","gtin13":"4251772541826","color":"Graphit",
   "image":[s65+"img/hero.webp",s65+"img/front.webp",s65+"img/back.webp",s65+"img/display.webp"],"offers":offer(s65,"29.95")},
  crumbs("SmartCharge 65","/smartcharge-65/")]}
cbp=B+"/kabel-240/"
CB={"@context":"https://schema.org","@graph":[ORG,
  {"@type":"Product","@id":cbp+"#product","name":"GREENMNKY SmartCharge Cable 240 – 240W USB-C Ladekabel mit Display, 1,5 m","description":cb_desc,"url":cbp,
   "brand":{"@type":"Brand","name":"GREENMNKY"},"sku":"CHA.GWT.CC240","gtin13":"4251772542038","color":"Schwarz",
   "image":[cbp+"img/k-hero-1200.webp",cbp+"img/k-display.webp",cbp+"img/k-laptop.webp",cbp+"img/cable-coil.webp"],"offers":offer(cbp,"24.95")},
  crumbs("SmartCharge Cable 240","/kabel-240/")]}
bb=B+"/blink-n-bass/"
bb_desc="Kompakter Bluetooth-Lautsprecher mit passiver Tieffrequenzmembran, RGB-Lichtmodi und eingebautem Magnet. Zwei Speaker per TWS koppelbar für echtes Stereo. Bluetooth 5.3, 600-mAh-Akku für bis zu 8 Stunden Musik, Laden per USB-C, Gehäuse aus recyceltem ABS. Mit Magnetic Ring und USB-C-Ladekabel."
BB={"@context":"https://schema.org","@graph":[ORG,
  {"@type":"Product","@id":bb+"#product","name":"Blink 'n' Bass – Mini Bluetooth Lautsprecher mit Magnet & RGB Licht","description":bb_desc,"url":bb,
   "brand":{"@type":"Brand","name":"GREENMNKY"},"sku":"GM.SP01",
   "image":[bb+"img/og-dhdl.webp",bb+"img/tile-loud.webp",bb+"img/tile-pair.webp"],"offers":offer(bb,"23.96")},
  crumbs("Blink 'n' Bass","/blink-n-bass/")]}
gp=B+"/gravur-powerbank/"
gp_desc="Powerbank mit 10.000 mAh, bis zu 22,5 W, integrierten Kabeln für USB-C und Lightning, digitaler Akkuanzeige und persönlicher LED-Gravur. Gehäuse mit 20 % recyceltem Material."
def offer_gravur(url,price):
    # Gravur: Bearbeitungszeit noch nicht festgelegt, deshalb ohne Lieferzeit. Personalisierte Ware: keine Rückgabe-Angabe.
    o=offer(url,price); o["shippingDetails"]={k:v for k,v in SHIP.items() if k!="deliveryTime"}; del o["hasMerchantReturnPolicy"]; return o
GP={"@context":"https://schema.org","@graph":[ORG,
  {"@type":"Product","@id":gp+"#product","name":"Powerbank 10.000 mAh mit integrierten Kabeln und leuchtender Gravur","description":gp_desc,"url":gp,
   "brand":{"@type":"Brand","name":"GREENMNKY"},"sku":"ZB.PB.10k_2",
   "image":[gp+"img/og.jpg",gp+"img/front-900.webp",gp+"img/cables.webp"],"offers":offer_gravur(gp,"34.95")},
  crumbs("Powerbank mit Gravur","/gravur-powerbank/")]}
HG={"@context":"https://schema.org","@graph":[ORG,{"@type":"WebSite","@id":B+"/#website","url":B+"/","name":"eazygadgetz","inLanguage":"de","publisher":SELLER}]}

def inject(path,data,marker):
    f=pathlib.Path(path); s=f.read_text()
    s=re.sub(r'<script type="application/ld\+json">.*?</script>\n','',s,flags=re.S)
    block='<script type="application/ld+json">\n'+json.dumps(data,ensure_ascii=False,separators=(",",":"))+'\n</script>\n'
    assert s.count(marker)==1,(path,marker)
    f.write_text(s.replace(marker,block+marker,1)); print(path,"ok")
R=pathlib.Path(__file__).parent
inject(R/"phototag/index.html",PG,'<link rel="preload" href="fonts/archivo.woff2"')
inject(R/"ring-ii/index.html",RG,'<link rel="preload" href="fonts/rubik.woff2"')
inject(R/"index.html",HG,'<link rel="preload" href="/ring-ii/fonts/rubik.woff2"')
inject(R/"smartcharge-140/index.html",SC,'<link rel="preload" href="fonts/rubik.woff2"')
inject(R/"smartcharge-65/index.html",S65,'<link rel="preload" href="fonts/rubik.woff2"')
inject(R/"kabel-240/index.html",CB,'<link rel="preload" href="fonts/rubik.woff2"')
inject(R/"blink-n-bass/index.html",BB,'<link rel="preload" href="/ring-ii/fonts/rubik.woff2"')
inject(R/"gravur-powerbank/index.html",GP,'<link rel="preload" href="/ring-ii/fonts/rubik.woff2"')
