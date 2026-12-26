"""Builds the Naya Shipping website (owner approved plan v3 + copy v3, 2026-12-16): one long page per language plus
Terms and Privacy. Plain HTML + CSS, no cookies of our own, no tracking; the one outside thing is the Google map (owner 2026-12-21); the only JavaScript is the tiny language-by-country redirect on "/". Output: ../site/
Rules: no prices, no transit times, no customs promises, no route, no Syrian city except the map location (owner 2026-12-21), no "guaranteed/cheapest", no "!",
no "our office/warehouse in China", buying for customers is said to be a paid service."""
from __future__ import annotations

import html
import json
import pathlib
import sys
from urllib.parse import quote

import os
ROOT = pathlib.Path(os.environ.get("NAYA_SITE_DIR") or pathlib.Path(__file__).resolve().parents[1] / "site")
ARTICLES_ON = os.environ.get("NAYA_ARTICLES", "1") == "1"   # articles approved by the owner 2026-12-20; NAYA_ARTICLES=0 hides them
WA = "963959392985"
WA_SHOW = "+963 959 392 985"
EMAIL = "info@nayashipping.com"
FB, IG = "https://www.facebook.com/nayashipping", "https://www.instagram.com/nayashipping"
UPDATED = {"ar": "21 ديسمبر 2026", "en": "21 December 2026", "zh": "2026年12月21日"}   # weight rule removed
UPDATED_PRIVACY = {"ar": "21 ديسمبر 2026", "en": "21 December 2026", "zh": "2026年12月21日"}   # hosting line fixed
GEO = "33.488304,36.258774"                 # Kafr Sousa, Damascus: the pin the owner gave (2026-12-21)
MAP_URL = f"https://maps.google.com/?q={GEO}"
LANGS = {"ar": ("", "عربي", "ar_AR"), "en": ("/en", "English", "en_US"), "zh": ("/zh", "中文", "zh_CN")}   # zh added 2026-12-21
ZH_PAGES = ("/", "/terms/", "/privacy/")     # articles stay Arabic + English


def variants(path):
    """Every language version of a page: {lang: path}."""
    base = path
    for pre in ("/en", "/zh"):
        if path.startswith(pre + "/"):
            base = path[len(pre):]
    out = {"ar": base, "en": "/en" + base}
    if base in ZH_PAGES:
        out["zh"] = "/zh" + base
    return out
def hreflangs(path):
    """hreflang -> path. The Saudi page /saudi/ (ar-SA) pairs with the three home pages."""
    homes = {"ar": "/", "en": "/en/", "zh": "/zh/"}
    if path == SA_PATH:
        return {"ar-SA": SA_PATH, **homes}
    vs = variants(path)
    return {**vs, "ar-SA": SA_PATH} if path in homes.values() else vs


ICON = (ROOT / "assets" / "icon.svg").read_text()
e = html.escape


def wa(text: str) -> str:
    return f"https://wa.me/{WA}?text={quote(text)}"


T = {
 "ar": dict(
  dir="rtl", lang="ar", other="/en/", other_label="English", home="/",
  title="نايا للشحن | الشحن من الصين إلى سوريا",
  desc="شحن جزئي (LCL) بالمتر المكعب وحاويات كاملة (FCL) من الصين إلى سوريا، والشراء من الصين. راسلنا على واتساب.",
  menu=[("how", "كيف نعمل"), ("services", "خدماتنا"), ("included", "ماذا يشمل"), ("faq", "أسئلة"), ("contact", "تواصل")],
  wa_btn="راسلنا على واتساب", wa_short="واتساب",
  msg="مرحباً نايا، أريد عرض سعر لشحنة من الصين.",
  msg_buy="مرحباً نايا، أريد أن تشتروا لي بضاعة من الصين.",
  msg_list="مرحباً نايا، أرسلوا لي قائمة الأسعار من فضلكم.",
  h1="بضاعتك من الصين إلى سوريا… بخطوات واضحة",
  lead="كرتونة أو حاوية كاملة، بضاعتك أو نشتريها لك. أرسل لنا ما تريد على واتساب ونرسل لك عرض السعر.",
  free="الحجز مجاني ولا دفع للحجز.",
  how_t="كيف نعمل",
  how=["أرسل لنا صورة أو رابط البضاعة، والكمية، واسم المورّد إن وُجد.", "نرسل لك عرض سعر يوضّح كل خطوة وكل تكلفة.",
       "تُستلم بضاعتك في الصين، ونرسل لك صورها وقياساتها قبل التحميل.", "تُشحن إلى سوريا، ونرسل لك رابطاً لتتبّع شحنتك."],
  nums="١٢٣٤",
  svc_t="خدماتنا",
  svc=[("الشحن الجزئي LCL، بالمتر المكعب", "لا تحتاج إلى ملء حاوية. تُشحن بضاعتك مع بضائع تجار آخرين وتدفع حسب حجمها.", ""),
       ("الحاوية الكاملة FCL", "حاوية 20 أو 40 قدماً لبضاعتك وحدك.", ""),
       ("نشتري لك من الصين", "ليس لديك مورّد؟ نبحث لك عن الموردين ونقارن العروض، وأنت تختار، ثم نشتري البضاعة ونصوّرها ونشحنها. للخدمة أجور نخبرك بها قبل أن نبدأ. حتى لو كانت قطعة واحدة.", "خدمة مدفوعة"),
       ("السيارات والآلات", "نشحن السيارات، ومنها الكهربائية الجديدة، وقطع السيارات والآلات. أرسل لنا الموديل والسنة وهل هي جديدة أم مستعملة.", "")],
  buy_btn="اطلب الشراء على واتساب",
  buy_steps=["أرسل صورة أو رابط والكمية", "نبحث ونقارن عروض الموردين", "أنت تختار العرض", "نشتري ونصوّر ونشحن"], buy_note="خدمة مدفوعة، نخبرك بأجورها قبل أن نبدأ.",
  inc_t="ماذا يشمل سعر الشحن", yes_t="يشمل", no_t="لا يشمل",
  yes=["الحجز مجاناً", "استلام البضاعة في الصين مع صور وقياسات", "التحميل والشحن إلى سوريا", "رابط تتبّع لكل شحنة"],
  no=["الجمارك والتخليص في سوريا (نعطيك تقديراً مكتوباً)", "التوصيل داخل سوريا (يمكن ترتيبه عند الطلب)",
      "نقل البضاعة من المورّد إلى مستودع الاستلام في الصين (نرتّبه عند الطلب بسعر منفصل)"],
  note="أقل حساب 1 متر مكعب حتى لو كانت الشحنة أصغر · الحساب حسب القياس عند الاستلام.",
  list_btn="اطلب قائمة الأسعار على واتساب",
  trust_t="لماذا تطمئن معنا",
  trust=["الحجز مجاني، ولا دفع للحجز", "صور وقياسات بضاعتك في الصين قبل التحميل", "عرض سعر مكتوب يوضّح كل تكلفة، وتقدير مكتوب للجمارك",
         "رابط تتبّع لكل شحنة", "تواصل مباشر على واتساب في كل خطوة"],
  ship_t="ماذا نشحن",
  ship=[("نشحن", "الملابس والأقمشة، الأدوات المنزلية والمطبخ، الإكسسوارات والهدايا، الألعاب، قطع الغيار، الأثاث، أدوات البناء والكهرباء، مواد التغليف، والسيارات والآلات."),
        ("اسألنا أولاً", "البطاريات والأجهزة التي فيها بطاريات، السوائل ومستحضرات التجميل، المغناطيس، المواد الغذائية، الأدوية، البضائع ذات العلامات التجارية."),
        ("لا نشحن", "الأسلحة والذخائر، المخدرات، المتفجرات والمواد القابلة للاشتعال، البضائع المقلّدة، وأي بضاعة ممنوعة.")],
  unsure="غير متأكد؟ أرسل لنا صورة البضاعة على واتساب.",
  faq_t="أسئلة",
  faq=[("كيف أبدأ؟", "أرسل لنا على واتساب صورة البضاعة أو رابطها والكمية، ونرسل لك عرض السعر."),
       ("كم سعر الشحن من الصين إلى سوريا؟", "يعتمد السعر على حجم البضاعة بالمتر المكعب ونوعها. أرسل لنا القياسات أو صورة البضاعة على واتساب ونرسل لك عرض سعر مكتوباً."),
       ("هل أدفع شيئاً للحجز؟", "لا، الحجز مجاني."),
       ("كم أقل كمية؟", "نشحن من كرتونة واحدة، وأقل حساب 1 متر مكعب."),
       ("ما هو الشحن الجزئي (LCL)؟", "تُشحن بضاعتك مع بضائع تجار آخرين في الحاوية نفسها، وتدفع حسب حجم بضاعتك فقط."),
       ("كيف أحسب المتر المكعب؟", "الطول × العرض × الارتفاع بالمتر لكل كرتونة، ثم اضربه بعدد الكراتين. مثال: كرتونة 60×40×30 سم = 0.072 م³، و50 كرتونة ≈ 3.6 م³."),
       ("ليس لدي مورّد، هل تشترون لي؟", "نعم، هذه خدمة مدفوعة: نبحث ونقارن وأنت تختار، ونخبرك بالأجور قبل أن نبدأ."),
       ("هل تشترون لي قطعة واحدة فقط؟", "نعم. الشراء من الصين خدمة مدفوعة حتى لو كانت قطعة واحدة، ونخبرك بأجورها قبل أن نبدأ."),
       ("هل تشحنون السيارات الكهربائية؟", "نعم، نشحن السيارات ومنها الكهربائية الجديدة، وقطع السيارات. أرسل لنا الموديل والسنة وهل هي جديدة أم مستعملة."),
       ("ماذا عن الجمارك؟", "الجمارك ليست ضمن سعر الشحن. نعطيك تقديراً مكتوباً، ويوضّح عرض السعر كل خطوة."),
       ("كم تستغرق الشحنة؟", "نخبرك بالمدة المتوقعة مع عرض السعر، لأنها تختلف حسب موعد الشحن."),
       ("أين أرسل بضاعتي في الصين؟", "نخبرك بعنوان مستودع الاستلام عند الحجز."),
       ("أين أستلم في سوريا؟", "نخبرك بالتفاصيل في عرض السعر، ويمكن ترتيب التوصيل عند الطلب."),
       ("هل تشحنون البطاريات؟", "بعض أنواعها فقط. أرسل لنا التفاصيل لنتأكد قبل الحجز."),
       ("هل تفحصون البضاعة قبل الشحن؟", "نصوّر بضاعتك ونقيسها عند الاستلام في الصين، ونرسل لك الصور قبل التحميل."),
       ("ما الأوراق التي أحتاجها؟", "فاتورة البضاعة وقائمة التعبئة من المورّد. ونخبرك بأي ورقة إضافية مع عرض السعر."),
       ("كيف أتابع شحنتي؟", "نرسل لك رابط تتبّع لكل شحنة، ونبقى معك على واتساب.")],
  contact_t="تواصل معنا", contact_lead="أسرع طريقة: واتساب.",
  loc_t="موقعنا", loc="كفرسوسة، دمشق، سوريا", dir_btn="الاتجاهات", hl="ar",
  social=("فيسبوك", "إنستغرام"), terms="الشروط", privacy="الخصوصية", rights="نايا للشحن",
  articles="مقالات", articles_lead="دليل عملي للتجار الذين يستوردون من الصين.", more_t="مقالات أخرى", published="نُشر",
  alt_shop="تاجر سعيد في محل مليء بالبضاعة", alt_buy="شخصان ينظران إلى هاتف ويختاران عرضاً",
 ),
 "en": dict(
  dir="ltr", lang="en", other="/", other_label="عربي", home="/en/",
  title="Naya Shipping | Shipping from China to Syria",
  desc="Part loads (LCL) per cubic metre and full containers (FCL) from China to Syria, and buying in China. Message us on WhatsApp.",
  menu=[("how", "How it works"), ("services", "Services"), ("included", "What's included"), ("faq", "Questions"), ("contact", "Contact")],
  wa_btn="Message us on WhatsApp", wa_short="WhatsApp",
  msg="Hello Naya, I'd like a quote for a shipment from China.",
  msg_buy="Hello Naya, I'd like you to buy goods for me in China.",
  msg_list="Hello Naya, please send me the price list.",
  h1="Your goods from China to Syria, in clear steps",
  lead="One carton or a full container, your goods or bought by us. Send us what you need on WhatsApp and we send you a quote.",
  free="Booking is free: no payment to book.",
  how_t="How it works",
  how=["Send us a photo or link of the goods, the quantity, and the supplier's name if you have one.", "We send you a quote that explains every step and every cost.",
       "Your goods are received in China, and we send you photos and measurements before loading.", "They ship to Syria, and you get a link to track your shipment."],
  nums="1234",
  svc_t="Services",
  svc=[("Part load (LCL), per cubic metre", "No need to fill a container. Your goods travel with other traders' goods and you pay for their volume.", ""),
       ("Full container (FCL)", "A 20 or 40 ft container just for your goods.", ""),
       ("We buy for you in China", "No supplier? We find suppliers and compare offers, you choose, then we buy, photograph and ship. The service has a fee we tell you before we start. Even one item.", "Paid service"),
       ("Cars and machines", "We ship cars, including new electric cars, car parts and machines. Send us the model, the year, and whether it is new or used.", "")],
  buy_btn="Ask us to buy on WhatsApp",
  buy_steps=["Send a photo or link and the quantity", "We search and compare supplier offers", "You choose the offer", "We buy, photograph and ship"], buy_note="A paid service: we tell you the fee before we start.",
  inc_t="What the shipping price includes", yes_t="Included", no_t="Not included",
  yes=["Free booking", "Receiving in China, with photos and measurements", "Loading and shipping to Syria", "A tracking link for every shipment"],
  no=["Syrian customs and clearance (written estimate provided)", "Delivery inside Syria (can be arranged)",
      "Transport from your supplier to the receiving warehouse in China (arranged on request, priced separately)"],
  note="Minimum charge 1 m³ even if the shipment is smaller · Billed on the measurements taken at receiving.",
  list_btn="Ask for the price list on WhatsApp",
  trust_t="Why you can trust us",
  trust=["Free booking, no payment to book", "Photos and measurements in China before loading", "A written quote with every cost, and a written customs estimate",
         "A tracking link for every shipment", "Direct contact on WhatsApp at every step"],
  ship_t="What we ship",
  ship=[("We ship", "Clothes and fabrics, home and kitchen goods, accessories and gifts, toys, spare parts, furniture, building and electrical goods, packaging, cars and machines."),
        ("Ask us first", "Batteries and devices with batteries, liquids and cosmetics, magnets, food, medicines, branded goods."),
        ("We don't ship", "Weapons and ammunition, drugs, explosives and flammable goods, counterfeit goods, or anything prohibited.")],
  unsure="Not sure? Send us a photo on WhatsApp.",
  faq_t="Questions",
  faq=[("How do I start?", "Send us a photo or link of the goods and the quantity on WhatsApp, and we send you a quote."),
       ("How much does shipping from China to Syria cost?", "It depends on the volume of your goods in cubic metres and the type of goods. Send us the sizes or a photo on WhatsApp and we send you a written quote."),
       ("Do I pay anything to book?", "No, booking is free."),
       ("What is the minimum?", "We ship from one carton, and the minimum charge is 1 m³."),
       ("What is a part load (LCL)?", "Your goods travel in the same container as other traders' goods, and you pay only for the volume of your goods."),
       ("How do I work out cubic metres?", "Length × width × height in metres for one carton, times the number of cartons. Example: a 60×40×30 cm carton = 0.072 m³, so 50 cartons ≈ 3.6 m³."),
       ("I have no supplier. Can you buy for me?", "Yes. It is a paid service: we search and compare, you choose, and we tell you the fee before we start."),
       ("Can you buy just one item for me?", "Yes. Buying in China is a paid service even for one item, and we tell you the fee before we start."),
       ("Do you ship electric cars?", "Yes, we ship cars, including new electric cars, and car parts. Send us the model, the year, and whether it is new or used."),
       ("What about customs?", "Customs are not included in the shipping price. We give you a written estimate, and the quote explains every step."),
       ("How long does it take?", "We tell you the expected time with the quote, because it depends on the shipping date."),
       ("Where do I send my goods in China?", "We give you the address of the receiving warehouse when you book."),
       ("Where do I collect in Syria?", "We give you the details in the quote, and delivery can be arranged."),
       ("Do you ship batteries?", "Some types only. Send us the details so we can check before booking."),
       ("Do you check the goods before shipping?", "We photograph and measure your goods when they are received in China, and send you the photos before loading."),
       ("What papers do I need?", "The commercial invoice and the packing list from your supplier. We tell you about any other paper with the quote."),
       ("How do I follow my shipment?", "You get a tracking link for every shipment, and we stay with you on WhatsApp.")],
  contact_t="Contact us", contact_lead="The fastest way is WhatsApp.",
  loc_t="Our location", loc="Kafr Sousa, Damascus, Syria", dir_btn="Directions", hl="en",
  social=("Facebook", "Instagram"), terms="Terms", privacy="Privacy", rights="Naya Shipping",
  articles="Articles", articles_lead="Practical guides for traders who import from China.", more_t="More articles", published="Published",
  alt_shop="A happy trader in a full shop", alt_buy="Two people choosing an offer on a phone",
 ),
 "zh": dict(
  dir="ltr", lang="zh", other="/", other_label="عربي", home="/zh/",
  title="Naya Shipping | 从中国发货到叙利亚",
  desc="从中国到叙利亚的拼箱（LCL，按立方米计费）和整箱（FCL）运输，以及在中国代购。请通过WhatsApp联系我们。",
  menu=[("how", "流程"), ("services", "服务"), ("included", "费用包含"), ("faq", "常见问题"), ("contact", "联系我们")],
  wa_btn="通过WhatsApp联系我们", wa_short="WhatsApp",
  msg="您好 Naya，我想咨询从中国发货的报价。",
  msg_buy="您好 Naya，我想请你们在中国帮我采购商品。",
  msg_list="您好 Naya，请把价格表发给我。",
  h1="您的货物从中国运到叙利亚，步骤清晰",
  lead="一箱货或一整个集装箱，您自己的货或由我们代购。通过WhatsApp告诉我们您的需求，我们给您发报价。",
  free="订舱免费：订舱无需付款。",
  how_t="流程",
  how=["发给我们货物的照片或链接、数量，如有供应商请提供供应商名称。", "我们给您发报价，说明每一个步骤和每一项费用。",
       "您的货物在中国收货，装货前我们发给您照片和尺寸。", "货物运往叙利亚，您会收到一个跟踪货物的链接。"],
  nums="1234",
  svc_t="服务",
  svc=[("拼箱（LCL），按立方米计费", "无需装满一个集装箱。您的货物与其他商家的货物一起运输，您只按货物体积付费。", ""),
       ("整箱（FCL）", "一个20尺或40尺集装箱，只装您的货物。", ""),
       ("在中国代购", "没有供应商？我们寻找供应商并比较报价，由您选择，然后我们采购、拍照并发货。这项服务收费，开始前会告诉您费用。一件也可以。", "付费服务"),
       ("汽车和机器", "我们运输汽车（包括新电动汽车）、汽车配件和机器。请告诉我们型号、年份，以及是新车还是二手车。", "")],
  buy_btn="通过WhatsApp委托我们代购",
  buy_steps=["发来照片或链接和数量", "我们寻找并比较供应商报价", "您选择报价", "我们采购、拍照并发货"], buy_note="付费服务：开始前会告诉您费用。",
  inc_t="运费包含什么", yes_t="包含", no_t="不包含",
  yes=["免费订舱", "在中国收货，并提供照片和尺寸", "装货并运往叙利亚", "每票货物一个跟踪链接"],
  no=[],
  note="即使货物不足1立方米，也按1立方米计费 · 按收货时测量的尺寸计费。",
  list_btn="通过WhatsApp索取价格表",
  trust_t="为什么可以信任我们",
  trust=["免费订舱，订舱无需付款", "装货前在中国拍照并测量", "书面报价列明每项费用，并提供书面清关费用估算",
         "每票货物一个跟踪链接", "每一步都可以通过WhatsApp直接联系"],
  ship_t="我们运输的货物",
  ship=[("可以运输", "服装和面料、家居和厨房用品、配饰和礼品、玩具、配件、家具、建材和电器、包装材料、汽车和机器。"),
        ("请先咨询", "电池及带电池的设备、液体和化妆品、磁铁、食品、药品、品牌商品。"),
        ("不运输", "武器弹药、毒品、爆炸物和易燃品、假冒商品，以及任何违禁品。")],
  unsure="不确定？通过WhatsApp发照片给我们。",
  faq_t="常见问题",
  faq=[("怎么开始？", "通过WhatsApp发给我们货物的照片或链接和数量，我们给您发报价。"),
       ("从中国运到叙利亚要多少钱？", "取决于货物的立方米体积和货物种类。通过WhatsApp发给我们尺寸或照片，我们给您发书面报价。"),
       ("订舱要付费吗？", "不需要，订舱免费。"),
       ("最低要求是多少？", "一箱起运，最低按1立方米计费。"),
       ("什么是拼箱（LCL）？", "您的货物与其他商家的货物装在同一个集装箱里，您只按自己货物的体积付费。"),
       ("怎么计算立方米？", "一箱的长×宽×高（米），再乘以箱数。例如：60×40×30厘米的箱子 = 0.072立方米，50箱约3.6立方米。"),
       ("我没有供应商，你们能帮我采购吗？", "可以。这是付费服务：我们寻找并比较，您来选择，开始前会告诉您费用。"),
       ("只买一件也可以吗？", "可以。在中国代购即使只有一件也是付费服务，开始前会告诉您费用。"),
       ("你们运电动汽车吗？", "是的，我们运输汽车（包括新电动汽车）和汽车配件。请告诉我们型号、年份，以及是新车还是二手车。"),
       ("清关怎么办？", "运费不包含清关费用。我们提供书面估算，报价会说明每一个步骤。"),
       ("需要多长时间？", "我们在报价时告诉您预计时间，因为这取决于发运日期。"),
       ("在中国把货发到哪里？", "订舱时我们会告诉您收货仓库的地址。"),
       ("在叙利亚哪里提货？", "我们会在报价中告诉您具体信息，也可以安排送货。"),
       ("你们运电池吗？", "只运部分类型。请把详细信息发给我们，以便在订舱前确认。"),
       ("发货前会检查货物吗？", "货物在中国收货时我们会拍照和测量，并在装货前把照片发给您。"),
       ("需要什么单证？", "供应商提供的商业发票和装箱单。如需其他单证，我们会在报价时告诉您。"),
       ("怎么跟踪我的货物？", "每票货物都有一个跟踪链接，我们也会在WhatsApp上随时跟进。")],
  contact_t="联系我们", contact_lead="最快的方式是WhatsApp。",
  loc_t="我们的位置", loc="叙利亚大马士革 Kafr Sousa", dir_btn="导航路线", hl="zh-CN",
  social=("Facebook", "Instagram"), terms="条款", privacy="隐私", rights="Naya Shipping",
  articles="文章", articles_lead="", more_t="", published="",
  alt_shop="一位满意的商家站在满货的店里", alt_buy="两个人在手机上选择报价",
 ),
}

# Saudi page /saudi/ (owner 2026-12-22: "Saudi and formal, not Syrian at all"). Formal Saudi business Arabic, the reader
# addressed in the respectful plural, «السلام عليكم» greetings, «المملكة». Same rules: no price, time, route, port,
# city or customs promise; no map (the pin is in Damascus). Keys not set here come from T["ar"].
T["sa"] = {**T["ar"], **dict(
  html_lang="ar-SA", home="/saudi/",
  title="نايا للشحن | الشحن والتوريد من الصين إلى السعودية",
  desc="شحن جزئي (LCL) بالمتر المكعب وحاويات كاملة (FCL) من الصين إلى المملكة العربية السعودية، وخدمة الشراء والتوريد من الصين. تواصلوا معنا عبر واتساب.",
  menu=[("how", "كيف نعمل"), ("services", "خدماتنا"), ("included", "ماذا يشمل"), ("faq", "الأسئلة الشائعة"), ("contact", "تواصلوا معنا")],
  wa_btn="تواصلوا معنا عبر واتساب", wa_short="واتساب",
  msg="السلام عليكم، أرغب في عرض سعر لشحنة من الصين إلى السعودية.",
  msg_buy="السلام عليكم، أرغب في شراء بضاعة من الصين عن طريقكم.",
  msg_list="السلام عليكم، أرجو إرسال قائمة الأسعار.",
  h1="بضاعتكم من الصين إلى المملكة… بخطوات واضحة",
  lead="من كرتون واحد إلى حاوية كاملة، سواء كانت البضاعة لدى موردكم أو نشتريها نيابةً عنكم. أرسلوا لنا طلبكم عبر واتساب، ونرسل لكم عرض السعر.",
  free="الحجز مجاني، ولا يلزم أي دفع عند الحجز.",
  how=["أرسلوا لنا صورة البضاعة أو رابطها، والكمية، واسم المورّد إن وُجد.", "نرسل لكم عرض سعر يوضّح كل خطوة وكل تكلفة.",
       "تُستلم بضاعتكم في الصين، ونرسل لكم صورها وقياساتها قبل التحميل.", "تُشحن البضاعة إلى المملكة، ونرسل لكم رابطاً لتتبّع الشحنة."],
  svc=[("الشحن الجزئي LCL بالمتر المكعب", "لا حاجة إلى تعبئة حاوية كاملة؛ تُشحن بضاعتكم مع بضائع تجار آخرين، وتدفعون حسب حجمها فقط.", ""),
       ("الحاوية الكاملة FCL", "حاوية 20 أو 40 قدماً مخصّصة لبضاعتكم وحدكم.", ""),
       ("الشراء والتوريد من الصين", "ليس لديكم مورّد؟ نبحث عن الموردين ونقارن عروضهم، وتختارون العرض المناسب، ثم نشتري البضاعة ونصوّرها ونشحنها إليكم. هذه خدمة مدفوعة نوضّح لكم أجورها قبل البدء، حتى لو كان الطلب قطعة واحدة.", "خدمة مدفوعة"),
       ("السيارات والمعدّات", "نشحن السيارات، ومنها السيارات الكهربائية الجديدة، وقطع غيار السيارات والمعدّات. أرسلوا لنا الطراز وسنة الصنع وهل هي جديدة أم مستعملة، ونتحقق معكم من اشتراطات الاستيراد قبل الحجز.", "")],
  buy_btn="اطلبوا الشراء عبر واتساب",
  buy_steps=["أرسلوا صورة أو رابطاً والكمية", "نبحث ونقارن عروض الموردين", "تختارون العرض المناسب", "نشتري ونصوّر ونشحن"],
  buy_note="خدمة مدفوعة، نوضّح لكم أجورها قبل البدء.",
  yes=["الحجز مجاناً", "استلام البضاعة في الصين مع الصور والقياسات", "التحميل والشحن إلى المملكة", "رابط تتبّع لكل شحنة"],
  no=["الجمارك والتخليص في المملكة (نقدّم لكم تقديراً مكتوباً)", "التوصيل داخل المملكة (يمكن ترتيبه عند الطلب)",
      "نقل البضاعة من المورّد إلى مستودع الاستلام في الصين (يُرتَّب عند الطلب بسعر منفصل)"],
  note="الحد الأدنى للاحتساب 1 متر مكعب حتى لو كانت الشحنة أصغر · يُحتسب الحجم وفق القياس عند الاستلام.",
  list_btn="اطلبوا قائمة الأسعار عبر واتساب",
  trust_t="لماذا تطمئنون معنا",
  trust=["الحجز مجاني، ولا دفع عند الحجز", "صور بضاعتكم وقياساتها في الصين قبل التحميل", "عرض سعر مكتوب يوضّح كل تكلفة، وتقدير مكتوب للجمارك",
         "رابط تتبّع لكل شحنة", "تواصل مباشر عبر واتساب في كل خطوة"],
  ship=[("نشحن", "الملابس والأقمشة، والأدوات المنزلية وأدوات المطبخ، والإكسسوارات والهدايا، والألعاب، وقطع الغيار، والأثاث، ومواد البناء والكهرباء، ومواد التغليف، والسيارات والمعدّات."),
        ("استفسروا أولاً", "البطاريات والأجهزة التي تحتوي على بطاريات، والسوائل ومستحضرات التجميل، والمغناطيس، والمواد الغذائية، والأدوية، والبضائع ذات العلامات التجارية."),
        ("لا نشحن", "الأسلحة والذخائر، والمخدرات، والمتفجرات والمواد القابلة للاشتعال، والبضائع المقلّدة، وأي بضاعة ممنوعة نظاماً.")],
  unsure="لستم متأكدين؟ أرسلوا لنا صورة البضاعة عبر واتساب.",
  faq_t="الأسئلة الشائعة",
  faq=[("كيف أبدأ؟", "أرسلوا لنا عبر واتساب صورة البضاعة أو رابطها والكمية، ونرسل لكم عرض السعر."),
       ("كم تكلفة الشحن من الصين إلى السعودية؟", "تعتمد التكلفة على حجم البضاعة بالمتر المكعب ونوعها. أرسلوا لنا القياسات أو صورة البضاعة عبر واتساب، ونرسل لكم عرض سعر مكتوباً."),
       ("هل أدفع شيئاً عند الحجز؟", "لا، الحجز مجاني."),
       ("ما أقل كمية يمكن شحنها؟", "نشحن ابتداءً من كرتون واحد، والحد الأدنى للاحتساب 1 متر مكعب."),
       ("ما هو الشحن الجزئي (LCL)؟", "تُشحن بضاعتكم مع بضائع تجار آخرين في الحاوية نفسها، وتدفعون حسب حجم بضاعتكم فقط."),
       ("كيف أحسب المتر المكعب؟", "اضربوا الطول × العرض × الارتفاع بالمتر لكل كرتون، ثم اضربوا الناتج في عدد الكراتين. مثال: كرتون 60×40×30 سم = 0.072 م³، و50 كرتوناً ≈ 3.6 م³."),
       ("ليس لدي مورّد، هل تشترون نيابةً عني؟", "نعم، وهي خدمة مدفوعة: نبحث ونقارن، وأنتم تختارون، ونوضّح لكم الأجور قبل البدء."),
       ("هل تشترون قطعة واحدة فقط؟", "نعم. الشراء من الصين خدمة مدفوعة حتى لو كان الطلب قطعة واحدة، ونوضّح لكم أجورها قبل البدء."),
       ("هل تشحنون السيارات الكهربائية؟", "نعم، نشحن السيارات ومنها الكهربائية الجديدة، وقطع غيار السيارات. أرسلوا لنا الطراز وسنة الصنع وحالتها، ونتحقق معكم من اشتراطات الاستيراد في المملكة قبل الحجز."),
       ("ماذا عن الجمارك؟", "الجمارك ليست ضمن سعر الشحن. نقدّم لكم تقديراً مكتوباً، ويوضّح عرض السعر كل خطوة."),
       ("كم تستغرق الشحنة؟", "نوضّح لكم المدة المتوقعة مع عرض السعر، لأنها تختلف حسب موعد الشحن."),
       ("أين أرسل بضاعتي في الصين؟", "نزوّدكم بعنوان مستودع الاستلام عند الحجز."),
       ("أين أستلم بضاعتي في المملكة؟", "نوضّح لكم التفاصيل في عرض السعر، ويمكن ترتيب التوصيل عند الطلب."),
       ("هل تشحنون البطاريات؟", "بعض أنواعها فقط. أرسلوا لنا التفاصيل لنتأكد قبل الحجز."),
       ("هل تفحصون البضاعة قبل الشحن؟", "نصوّر بضاعتكم ونقيسها عند استلامها في الصين، ونرسل لكم الصور قبل التحميل."),
       ("ما المستندات المطلوبة؟", "فاتورة البضاعة وقائمة التعبئة من المورّد، وقد تحتاج بعض المنتجات إلى شهادات مطابقة. نوضّح لكم أي مستند إضافي مع عرض السعر."),
       ("كيف أتابع شحنتي؟", "نرسل لكم رابط تتبّع لكل شحنة، ونبقى على تواصل معكم عبر واتساب.")],
  contact_t="تواصلوا معنا", contact_lead="أسرع طريقة للتواصل: واتساب.",
)}
SA_PATH = "/saudi/"

LEGAL = {
 "ar": {
  "terms": ("الشروط", [
   ("من نحن", "«نايا للشحن» (Naya Shipping) اسم تجاري. للتواصل: " + EMAIL),
   ("هذا الموقع", "يقدّم هذا الموقع معلومات عامة فقط، وليس عرضاً ملزماً أو عقداً. لا نقبل أي دفعة عبر هذا الموقع."),
   ("عروض الأسعار", "طلب عرض السعر مجاني ودون أي التزام. يصبح العرض سارياً فقط عندما نؤكده لك كتابياً على واتساب أو بالبريد الإلكتروني، وللبضاعة الموصوفة فيه فقط. الشراء نيابةً عنك خدمة مدفوعة، وتُتفق أجورها كتابياً قبل أن نبدأ."),
   ("بضاعتك", "عليك أن تصف بضاعتك بدقة، وأن تتأكد من أنه يجوز قانونياً تصديرها من الصين ودخولها إلى سوريا، وأن تقدّم الأوراق التي نطلبها. أقل حساب 1 متر مكعب، والحساب حسب قياساتنا."),
   ("بضائع لا نقبلها", "البضائع المذكورة تحت «لا نشحن» في الصفحة الرئيسية، وأي بضاعة نرى أنها مخالفة للقانون."),
   ("الشحنات", "تُؤكَّد كل شحنة كتابياً بشروطها الخاصة."),
   ("التعديلات", "قد نحدّث هذه الشروط، ويظهر تاريخ آخر تحديث في أعلى الصفحة."),
   ("التواصل", EMAIL + " أو واتساب.")]),
  "privacy": ("الخصوصية", [
   ("من نحن", "نايا للشحن. للتواصل بشأن بياناتك: " + EMAIL),
   ("ما نجمعه", "ما ترسله لنا على واتساب أو فيسبوك أو إنستغرام أو بالبريد الإلكتروني: اسمك ورقم هاتفك وتفاصيل بضاعتك وصورها."),
   ("هذا الموقع", "لا حسابات ولا نماذج، ولا نستخدم ملفات تعريف ارتباط (كوكيز) ولا أدوات تتبّع. الخريطة في الصفحة الرئيسية من Google: عند تحميلها يصل عنوان IP الخاص بك إلى Google، وقد تضع Google ملفات كوكيز خاصة بها وفق سياسة الخصوصية لديها. الموقع مستضاف على خادم نستأجره، ويسجّل الخادم عناوين IP للزوار في سجلات تقنية لأغراض أمنية فقط، ولا نستخدمها لأي شيء آخر."),
   ("واتساب وفيسبوك وإنستغرام", "تديرها شركة Meta، وتتعامل مع رسائلك وفق سياسة الخصوصية الخاصة بها، بما في ذلك عندما تصل إلينا عبر إعلان."),
   ("لماذا نستخدم بياناتك", "للرد عليك، وإعداد عروض الأسعار، وتنفيذ شحناتك."),
   ("مع من نشاركها", "فقط مع الجهات اللازمة لنقل شحنتك، مثل شركات الشحن والنقل، وفقط عندما تشحن معنا. لا نبيع بياناتك أبداً."),
   ("مدة الاحتفاظ", "نحتفظ ببياناتك فقط ما دمنا نحتاجها للرد عليك وتنفيذ شحناتك."),
   ("حقوقك", "يمكنك أن تطلب منا الاطلاع على بياناتك أو تصحيحها أو حذفها عبر " + EMAIL),
   ("التعديلات", "قد نحدّث هذه الصفحة، ويظهر تاريخ آخر تحديث في أعلاها.")]),
  "updated": "آخر تحديث",
 },
 "en": {
  "terms": ("Terms", [
   ("Who we are", "\"Naya Shipping\" («نايا للشحن») is a trade name. Contact: " + EMAIL),
   ("This website", "This website gives general information only. It is not a binding offer or a contract. We do not accept any payment through this website."),
   ("Quotes", "Asking for a quote is free and without obligation. A quote applies only when we confirm it to you in writing, on WhatsApp or by email, and only for the goods it describes. Buying goods for you is a paid service, and its fee is agreed in writing before we start."),
   ("Your goods", "You must describe your goods accurately, make sure they may legally leave China and enter Syria, and provide the documents we ask for. The minimum charge is 1 m³, billed on our measurements."),
   ("Goods we refuse", "The goods listed under \"We don't ship\" on the home page, and any goods we believe are illegal."),
   ("Shipments", "Each shipment is confirmed in writing, with its own terms."),
   ("Changes", "We may update these terms. The date at the top shows the latest version."),
   ("Contact", EMAIL + " or WhatsApp.")]),
  "privacy": ("Privacy", [
   ("Who we are", "Naya Shipping. For anything about your data: " + EMAIL),
   ("What we collect", "Whatever you send us on WhatsApp, Facebook, Instagram or by email: your name, phone number, and details and photos of your goods."),
   ("This website", "No accounts and no forms, and we use no cookies and no tracking. The map on the home page comes from Google: when it loads, Google receives your IP address and may set its own cookies under its privacy policy. The site is hosted on a server we rent. The server records visitors' IP addresses in technical logs for security only, and we don't use them for anything else."),
   ("WhatsApp, Facebook and Instagram", "These are run by Meta, which handles your messages under its own privacy policy, including when you reach us through an ad."),
   ("Why we use your data", "To reply to you, prepare quotes and handle your shipments."),
   ("Who we share it with", "Only the companies needed to move your shipment, such as shipping and transport companies, and only when you ship with us. We never sell your data."),
   ("How long we keep it", "Only as long as we need it to reply to you and handle your shipments."),
   ("Your rights", "You can ask us to show, correct or delete your data: " + EMAIL),
   ("Changes", "We may update this page. The date at the top shows the latest version.")]),
  "updated": "Last updated",
 },
 "zh": {
  "terms": ("条款", [
   ("我们是谁", "“Naya Shipping”（«نايا للشحن»）是一个商号。联系方式：" + EMAIL),
   ("本网站", "本网站仅提供一般信息，不构成有约束力的要约或合同。我们不通过本网站收取任何款项。"),
   ("报价", "索取报价免费且无任何义务。报价仅在我们通过WhatsApp或电子邮件以书面形式向您确认后才有效，且仅适用于报价中所述的货物。为您代购商品是付费服务，费用在开始前以书面形式约定。"),
   ("您的货物", "您必须准确描述您的货物，确保货物可以合法出口中国并进入叙利亚，并提供我们要求的单证。最低按1立方米计费；按我们的测量计费。"),
   ("我们拒收的货物", "首页“不运输”中列出的货物，以及我们认为违法的任何货物。"),
   ("货运", "每票货物均以书面形式确认，并适用其各自的条款。"),
   ("修改", "我们可能会更新这些条款。页面顶部的日期显示最新版本。"),
   ("联系方式", EMAIL + " 或 WhatsApp。")]),
  "privacy": ("隐私", [
   ("我们是谁", "Naya Shipping。关于您的数据的任何问题：" + EMAIL),
   ("我们收集什么", "您通过WhatsApp、Facebook、Instagram或电子邮件发给我们的内容：您的姓名、电话号码，以及货物的详细信息和照片。"),
   ("本网站", "无账户、无表单，我们不使用Cookie，也不进行跟踪。首页地图由Google提供：加载时，Google会收到您的IP地址，并可能根据其隐私政策设置自己的Cookie。本网站托管于我们租用的服务器上。服务器仅出于安全目的在技术日志中记录访客的IP地址，我们不会将其用于任何其他用途。"),
   ("WhatsApp、Facebook和Instagram", "这些平台由Meta运营，Meta按照其自己的隐私政策处理您的消息，包括您通过广告联系我们时。"),
   ("我们为什么使用您的数据", "为了回复您、准备报价以及处理您的货运。"),
   ("我们与谁共享", "仅与运输您的货物所必需的公司共享，例如航运和运输公司，且仅在您与我们发货时。我们绝不出售您的数据。"),
   ("保存多久", "仅在我们回复您和处理您的货运所需的时间内保存。"),
   ("您的权利", "您可以要求我们查看、更正或删除您的数据：" + EMAIL),
   ("修改", "我们可能会更新本页面。页面顶部的日期显示最新版本。")]),
  "updated": "最后更新",
 },
}

CSS = """
@font-face{font-family:NayaW;src:url(/assets/cairo-800.woff) format('woff');font-weight:800;unicode-range:U+0041-005A;font-display:swap}
@font-face{font-family:NayaS;src:url(/assets/cairo-600.woff) format('woff');font-weight:600;font-display:swap}
@font-face{font-family:NayaA;src:url(/assets/cairo-700ar.woff) format('woff');font-weight:700;font-display:swap}
:root{--teal:#0d6e78;--navy:#10313f;--gold:#e0a43a;--cream:#f6f1e7;--line:#e7dfd0}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:76px}
body{margin:0;font-family:system-ui,-apple-system,"Segoe UI","Noto Sans Arabic","Noto Sans",Tahoma,sans-serif;color:var(--navy);background:#fff;line-height:1.65;font-size:17px}
html[lang=zh] body{font-family:system-ui,-apple-system,"PingFang SC","Microsoft YaHei","Noto Sans SC","Noto Sans CJK SC",sans-serif}
a{color:var(--teal)}img{max-width:100%;display:block}
.wrap{max-width:1080px;margin:0 auto;padding:0 20px}
header{position:sticky;top:0;z-index:20;background:rgba(255,255,255,.96);border-bottom:1px solid var(--line);backdrop-filter:blur(6px)}
.bar{display:flex;align-items:center;gap:18px;height:64px}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--navy);direction:ltr}
.brand svg{width:38px;height:38px}
.wm{line-height:1}.wm b{display:block;font-family:NayaW,system-ui;font-weight:800;font-size:22px;letter-spacing:2.5px}
.wm i{display:block;font-style:normal;font-family:NayaS,system-ui;font-weight:600;font-size:8.5px;letter-spacing:4.6px;color:var(--teal);margin-top:3px}
.wm s{display:block;text-decoration:none;font-family:NayaA,system-ui;font-weight:700;font-size:12px;color:var(--gold);margin-top:2px;direction:rtl;text-align:center}
nav.menu{display:flex;gap:18px;margin-inline-start:auto}nav.menu a{text-decoration:none;color:var(--navy);font-size:15px;font-weight:600}
nav.menu a:hover{color:var(--teal)}
.lang{font-size:14px;font-weight:700;text-decoration:none}
.btn{display:inline-flex;align-items:center;gap:8px;background:var(--teal);color:#fff;text-decoration:none;font-weight:700;padding:12px 22px;border-radius:999px;border:0}
.btn:hover{background:#0a5a62}.btn.gold{background:var(--gold);color:var(--navy)}.btn.gold:hover{background:#d4952a}
.btn.ghost{background:#fff;color:var(--teal);border:2px solid var(--teal);padding:10px 20px}
.btn svg{width:20px;height:20px;flex:0 0 20px}
.bar .btn{padding:9px 16px;font-size:15px}
.hero{background:linear-gradient(160deg,var(--navy) 0%,#164556 60%,var(--teal) 130%);color:#fff;overflow:hidden}
.hero .wrap{display:grid;grid-template-columns:1.15fr .85fr;gap:36px;align-items:center;padding-top:56px;padding-bottom:56px}
.hero h1{font-size:44px;line-height:1.25;margin:0 0 16px;font-weight:800}
.hero p.lead{font-size:19px;color:#d9ecee;margin:0 0 26px;max-width:560px}
.hero .free{font-size:15px;color:#cfe3e4;margin-top:12px}
.hero img{border-radius:24px;box-shadow:0 24px 60px rgba(0,0,0,.35);aspect-ratio:640/750;object-fit:cover;width:100%}
section{padding:64px 0}section.alt{background:var(--cream)}
h2{font-size:32px;margin:0 0 26px;line-height:1.3}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;counter-reset:s}
.step{background:#fff;border:1px solid var(--line);border-radius:18px;padding:22px}
.step .n{width:42px;height:42px;border-radius:12px;background:var(--gold);color:var(--navy);display:grid;place-items:center;font-weight:800;font-size:20px;margin-bottom:12px}
.step p{margin:0;font-size:16px}
.cards{display:grid;grid-template-columns:repeat(2,1fr);gap:18px}
.card{background:#fff;border:1px solid var(--line);border-radius:20px;padding:26px;position:relative}
.card h3{margin:0 0 8px;font-size:21px}.card p{margin:0;color:#3d5560}
.tag{display:inline-block;margin-bottom:8px;background:var(--gold);color:var(--navy);font-size:12px;font-weight:800;padding:3px 10px;border-radius:999px}
.split{display:grid;grid-template-columns:1fr 1fr;gap:36px;align-items:center;margin-top:34px}
.split img{border-radius:22px;aspect-ratio:640/560;object-fit:cover;width:100%}
.mini{list-style:none;padding:0;margin:0 0 14px}.mini li{display:flex;gap:12px;align-items:center;margin:0 0 10px;font-weight:600}
.mini b{flex:0 0 32px;height:32px;border-radius:10px;background:var(--gold);display:grid;place-items:center;font-weight:800}
.inc{display:grid;grid-template-columns:1fr 1fr;gap:18px}.inc.one{grid-template-columns:1fr;max-width:640px}
.box{background:#fff;border-radius:20px;padding:24px 26px;border:1px solid var(--line)}
.box h3{margin:0 0 12px;font-size:20px}.box ul{list-style:none;margin:0;padding:0}.box li{display:flex;gap:10px;margin:0 0 10px}
.ok{color:var(--teal);font-weight:800}.no{color:#b3261e;font-weight:800}
.note{margin:18px 0 22px;background:#fff;border-inline-start:5px solid var(--gold);padding:14px 18px;border-radius:12px;font-size:16px}
.trust{display:grid;grid-template-columns:repeat(5,1fr);gap:14px;list-style:none;padding:0;margin:0}
.trust li{background:#fff;border:1px solid var(--line);border-radius:18px;padding:18px;font-weight:600;font-size:15.5px}
.trust li::before{content:"✓";display:block;color:var(--teal);font-size:22px;font-weight:800;margin-bottom:6px}
.ship{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.ship .box h3{font-size:18px}.ship .box p{margin:0;color:#3d5560;font-size:16px}
.unsure{margin-top:18px;font-weight:600}
details{background:#fff;border:1px solid var(--line);border-radius:16px;margin:0 0 10px;padding:0 20px}
summary{cursor:pointer;font-weight:700;padding:16px 0;list-style:none}summary::-webkit-details-marker{display:none}
summary::after{content:"+";float:inline-end;color:var(--teal);font-size:22px;line-height:1}details[open] summary::after{content:"–"}
details p{margin:0 0 16px;color:#3d5560}
.contact{text-align:center}.contact .row{display:flex;flex-wrap:wrap;gap:12px;justify-content:center;margin-top:18px}
.loc{text-align:center}.loc h2{margin-bottom:8px}.loc p{margin:0 0 18px}.loc iframe{display:block;width:100%;height:380px;border:0;border-radius:20px;margin:0 0 20px;background:var(--line)}
.contact .phone{font-size:22px;font-weight:800;margin-top:16px;direction:ltr}
footer{background:var(--navy);color:#cfe3e4;padding:26px 0 90px;font-size:15px}
footer .wrap{display:flex;flex-wrap:wrap;gap:14px;justify-content:space-between;align-items:center}footer a{color:#fff}
.wa-bar{display:none}
.legal{max-width:760px;margin:0 auto;padding:48px 20px}.legal h1{font-size:34px;margin:0 0 4px}.legal .upd{color:#6b7c82;margin:0 0 26px}
.legal h2{font-size:20px;margin:24px 0 6px}.legal p{margin:0;color:#3d5560}
.art p{margin:0 0 14px;font-size:18px;line-height:1.8}.art ul,.art ol{margin:0 0 16px;padding-inline-start:22px;color:#3d5560;font-size:18px;line-height:1.8}
.art li{margin:4px 0}.art ol.num{list-style:none;padding:0}.art ol.num b{color:var(--teal)}.art h2{font-size:23px;margin:28px 0 10px}.arts{list-style:none;padding:0;margin:20px 0 0;display:grid;gap:14px}
.arts a{display:block;text-decoration:none;color:var(--navy);background:#fff;border:1px solid var(--line);border-radius:18px;padding:20px 22px}
.arts a:hover{border-color:var(--teal)}.arts b{display:block;font-size:19px;margin-bottom:4px}.arts span{color:#3d5560;font-size:15px}
.more{margin-top:34px;padding-top:20px;border-top:1px solid var(--line)}.more h3{margin:0 0 8px;font-size:17px}.more a{display:block;margin:6px 0}
@media(max-width:900px){nav.menu{display:none}.hero .wrap,.split{grid-template-columns:1fr}.hero h1{font-size:32px}.steps{grid-template-columns:1fr 1fr}
 .trust{grid-template-columns:1fr 1fr}.ship,.inc,.cards{grid-template-columns:1fr}h2{font-size:26px}.hero img{max-width:420px;max-height:300px;aspect-ratio:auto;object-position:50% 25%}
 .bar .btn{display:none}.wa-bar{display:flex;position:fixed;inset-inline:0;bottom:0;z-index:30;padding:10px 14px calc(10px + env(safe-area-inset-bottom));background:var(--navy)}
 .wa-bar .btn{flex:1;justify-content:center;background:#25d366;color:#08331a}}
@media(max-width:480px){body{font-size:16px}.steps{grid-template-columns:1fr}section{padding:46px 0}.hero .wrap{padding-top:34px}}
"""

WA_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M12 2a10 10 0 00-8.6 15.1L2 22l5-1.3A10 10 0 1012 2zm0 18.2'
           'a8.2 8.2 0 01-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1112 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 01-2-1.2 7.4 7.4 0 01-1.4-1.7c-.1-.2 0-.4.1-.5l.4-.4.2-.4v-.4l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 00-.7.3 3 3 0 00-.9 2.2 5.2 5.2 0 001.1 2.7 11.8 11.8 0 004.5 4c.6.3 1.1.4 1.5.5a3.6 3.6 0 001.7.1 2.8 2.8 0 001.8-1.3 2.3 2.3 0 00.2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg>')


def brand(t):
    return (f'<a class="brand" href="{t["home"]}" aria-label="Naya Shipping">{ICON}<span class="wm"><b>NAYA</b><i>SHIPPING</i>'
            f'<s>نايا للشحن</s></span></a>')


# Language by country (owner 2026-12-21): only on the Arabic home page "/", only for a visitor arriving from outside
# the site. Country comes from the device time zone (no IP lookup, no cookies, no storage); everywhere
# else it is English, whatever the browser language (owner 2026-12-21: "I open it in Turkey, it should default to English").
# Search and preview bots are never redirected, so "/" stays indexed in Arabic.
# Saudi Arabia (time zone Asia/Riyadh) goes to the Saudi page /saudi/ (owner 2026-12-23).
AR_TZ = ("Asia/Damascus Asia/Beirut Asia/Amman Asia/Baghdad Asia/Kuwait Asia/Riyadh Asia/Bahrain Asia/Qatar Asia/Dubai "
         "Asia/Muscat Asia/Aden Asia/Gaza Asia/Hebron Africa/Cairo Africa/Tripoli Africa/Tunis Africa/Algiers "
         "Africa/Casablanca Africa/El_Aaiun Africa/Khartoum Africa/Nouakchott Africa/Djibouti Africa/Mogadishu Indian/Comoro")
ZH_TZ = "Asia/Shanghai Asia/Urumqi Asia/Chongqing Asia/Chungking Asia/Harbin Asia/Kashgar PRC Asia/Hong_Kong Asia/Macau"
GEO_JS = ('(function(){try{var n=navigator,u=n.userAgent||"";if(n.webdriver||/bot|crawl|spider|slurp|preview|lighthouse|facebookexternal|whatsapp/i.test(u))return;'
          'var r=document.referrer;if(r&&r.indexOf(location.host)>-1)return;'
          'var z=(Intl.DateTimeFormat().resolvedOptions().timeZone||"");'
          f'var A="{AR_TZ}".split(" "),C="{ZH_TZ}".split(" "),g;'
          'if(z=="Asia/Riyadh")g="/saudi/";else{if(A.indexOf(z)>-1)return;g=C.indexOf(z)>-1?"/zh/":"/en/"}'
          'location.replace(g+location.search+location.hash)}catch(e){}})();')


def head(t, title, desc, path, ld=None, noindex=False):
    me = "https://nayashipping.com" + path
    vs = hreflangs(path)
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="https://nayashipping.com{u}">' for l, u in vs.items())
    og_alt = "".join(f'<meta property="og:locale:alternate" content="{LANGS[l][2]}">' for l in vs if l in LANGS and l != t["lang"])
    ldj = ('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
           + "</script>") if ld else ""
    geo = f"<script>{GEO_JS}</script>" if path == "/" and t["lang"] == "ar" else ""
    return f"""<!doctype html><html lang="{t.get('html_lang', t['lang'])}" dir="{t['dir']}"><head><meta charset="utf-8">{geo}
<meta name="viewport" content="width=device-width, initial-scale=1"><title>{e(title)}</title>
<meta name="description" content="{e(desc)}"><link rel="canonical" href="{me}">
{alts}
<link rel="alternate" hreflang="x-default" href="https://nayashipping.com{vs['ar']}">{'<meta name="robots" content="noindex">' if noindex else ''}
<link rel="icon" href="/assets/icon.svg" type="image/svg+xml"><meta name="theme-color" content="#10313f">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{me}"><meta property="og:image" content="https://nayashipping.com/assets/og-{'ar' if t['lang'] == 'ar' else 'en'}.jpg">
<meta property="og:locale" content="{'ar_SA' if t.get('html_lang') == 'ar-SA' else LANGS[t['lang']][2]}">{og_alt}
<meta property="og:site_name" content="{e(t['rights'])}"><meta name="twitter:card" content="summary_large_image">
{ldj}
<style>{CSS}</style></head><body>"""


def header(t, anchors=True):
    menu = "".join(f'<a href="{t["home"] if not anchors else ""}#{k}">{e(v)}</a>' for k, v in t["menu"])
    return (f'<header><div class="wrap bar">{brand(t)}<nav class="menu" aria-label="Sections">{menu}</nav>'
            + "".join(f'<a class="lang" href="{LANGS[l][0]}/" hreflang="{l}" lang="{l}">{LANGS[l][1]}</a>' for l in LANGS if l != t["lang"]) +
            f'<a class="btn" href="{wa(t["msg"])}">{WA_ICON}{e(t["wa_short"])}</a></div></header>')


def footer(t):
    p = LANGS[t["lang"]][0]
    art = f'<a href="{p}/articles/">{e(t["articles"])}</a> · ' if ARTICLES_ON and t["lang"] != "zh" else ""
    return (f'<footer><div class="wrap"><span>© 2026 {e(t["rights"])}</span><span><a href="{p}/terms/">{e(t["terms"])}</a> · '
            f'<a href="{p}/privacy/">{e(t["privacy"])}</a> · {art}<a href="mailto:{EMAIL}">{EMAIL}</a></span></div></footer>'
            f'<div class="wa-bar"><a class="btn" href="{wa(t["msg"])}">{WA_ICON}{e(t["wa_btn"])}</a></div></body></html>')


SITE = "https://nayashipping.com"
INDEXNOW_KEY = "7de6b2951b9ebee35dbe977d75ad6ab3"   # public by design: Bing/IndexNow checks /<key>.txt


def schema(lang):
    """Structured data (SEO/AEO/GEO, 2026-12-20): only what the page already says. No price, time, street address or
    company number (no company registered yet); the map pin since 2026-12-21."""
    t = T[lang]
    url = SITE + t["home"]
    org = {"@type": "Organization", "@id": SITE + "/#org", "name": "Naya Shipping", "alternateName": "نايا للشحن",
           "url": SITE + "/", "logo": SITE + "/assets/logo-512.png", "image": SITE + f"/assets/og-{'ar' if lang == 'ar' else 'en'}.jpg",
           "email": EMAIL, "sameAs": [FB, IG],
           "contactPoint": {"@type": "ContactPoint", "contactType": "customer service", "telephone": "+963-959-392-985",
                            "url": f"https://wa.me/{WA}", "email": EMAIL, "availableLanguage": ["ar", "en"]},
           **({} if lang == "sa" else {"location": {"@type": "Place", "name": t["loc"], "hasMap": MAP_URL,
                        "geo": {"@type": "GeoCoordinates", "latitude": float(GEO.split(",")[0]), "longitude": float(GEO.split(",")[1])}}})}
    site = {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Naya Shipping",
            "alternateName": "نايا للشحن", "inLanguage": ["ar", "en", "zh"], "publisher": {"@id": SITE + "/#org"}}
    page = {"@type": "WebPage", "@id": url + "#page", "url": url, "name": t["title"], "description": t["desc"],
            "inLanguage": t.get("html_lang", lang), "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": SITE + "/#org"},
            "primaryImageOfPage": SITE + "/assets/shop-full.webp"}
    syria = {"@type": "Country", "name": {"ar": "سوريا", "en": "Syria", "zh": "叙利亚", "sa": "المملكة العربية السعودية"}[lang]}
    services = [{"@type": "Service", "@id": url + f"#service-{i + 1}", "name": h, "description": d, "provider": {"@id": SITE + "/#org"},
                 "areaServed": syria, "availableChannel": {"@type": "ServiceChannel", "serviceUrl": f"https://wa.me/{WA}"},
                 "serviceType": ("Freight shipping", "Freight shipping", "Sourcing", "Vehicle and machinery shipping")[i]}
                for i, (h, d, _) in enumerate(t["svc"])]
    faq = {"@type": "FAQPage", "@id": url + "#faq", "inLanguage": t.get("html_lang", lang),
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}
    howto = {"@type": "HowTo", "@id": url + "#how", "name": t["how_t"], "inLanguage": t.get("html_lang", lang),
             "step": [{"@type": "HowToStep", "position": i + 1, "text": x} for i, x in enumerate(t["how"])]}
    return {"@context": "https://schema.org", "@graph": [org, site, page, *services, faq, howto]}


def home(lang):
    t = T[lang]
    steps = "".join(f'<li class="step"><div class="n">{t["nums"][i]}</div><p>{e(s)}</p></li>' for i, s in enumerate(t["how"]))
    cards = "".join(f'<div class="card">{f"<span class=tag>{e(tag)}</span>" if tag else ""}<h3>{e(h)}</h3><p>{e(p)}</p></div>'
                    for h, p, tag in t["svc"])
    yes = "".join(f'<li><span class="ok">✓</span><span>{e(x)}</span></li>' for x in t["yes"])
    trust = "".join(f"<li>{e(x)}</li>" for x in t["trust"])
    ship = "".join(f'<div class="box"><h3>{e(h)}</h3><p>{e(p)}</p></div>' for h, p in t["ship"])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in t["faq"])
    path = t["home"]
    return (head(t, t["title"], t["desc"], path, ld=schema(lang)) + header(t) + f"""<main>
<div class="hero"><div class="wrap"><div><h1>{e(t['h1'])}</h1><p class="lead">{e(t['lead'])}</p>
<a class="btn gold" href="{wa(t['msg'])}">{WA_ICON}{e(t['wa_btn'])}</a><p class="free">{e(t['free'])}</p></div>
<img src="/assets/shop-full.webp" width="640" height="750" alt="{e(t['alt_shop'])}" fetchpriority="high"></div></div>
{"" if lang == "sa" else f'''<section id="location" class="alt loc"><div class="wrap"><h2>{e(t['loc_t'])}</h2><p>{e(t['loc'])}</p>
<iframe src="https://maps.google.com/maps?q={GEO}&amp;z=16&amp;hl={t['hl']}&amp;output=embed" title="{e(t['loc_t'])}: {e(t['loc'])}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
<a class="btn" href="https://www.google.com/maps/dir/?api=1&amp;destination={GEO}" target="_blank" rel="noopener">{e(t['dir_btn'])}</a></div></section>'''}
<section id="how"><div class="wrap"><h2>{e(t['how_t'])}</h2><ol class="steps" style="list-style:none;padding:0;margin:0">{steps}</ol></div></section>
<section id="services" class="alt"><div class="wrap"><h2>{e(t['svc_t'])}</h2><div class="cards">{cards}</div>
<div class="split"><img src="/assets/together.webp" width="640" height="750" alt="{e(t['alt_buy'])}" loading="lazy">
<div><h3 style="font-size:24px;margin:0 0 14px">{e(t['svc'][2][0])}</h3><ol class="mini">{"".join(f"<li><b>{t['nums'][i]}</b>{e(x)}</li>" for i, x in enumerate(t['buy_steps']))}</ol><p style="margin:0 0 18px;color:#3d5560;font-size:15px">{e(t['buy_note'])}</p>
<a class="btn" href="{wa(t['msg_buy'])}">{WA_ICON}{e(t['buy_btn'])}</a></div></div></div></section>
<section id="included"><div class="wrap"><h2>{e(t['inc_t'])}</h2><div class="inc one"><div class="box" style="background:var(--cream)"><h3>{e(t['yes_t'])}</h3><ul>{yes}</ul></div></div><p class="note">{e(t['note'])}</p>
<a class="btn ghost" href="{wa(t['msg_list'])}">{WA_ICON}{e(t['list_btn'])}</a></div></section>
<section class="alt"><div class="wrap"><h2>{e(t['trust_t'])}</h2><ul class="trust">{trust}</ul></div></section>
<section><div class="wrap"><h2>{e(t['ship_t'])}</h2><div class="ship">{ship}</div><p class="unsure">{e(t['unsure'])}</p></div></section>
<section id="faq" class="alt"><div class="wrap" style="max-width:820px"><h2>{e(t['faq_t'])}</h2>{faq}</div></section>
<section id="contact" class="contact"><div class="wrap"><h2>{e(t['contact_t'])}</h2><p>{e(t['contact_lead'])}</p>
<div class="row"><a class="btn gold" href="{wa(t['msg'])}">{WA_ICON}{e(t['wa_btn'])}</a></div><div class="phone">{WA_SHOW}</div>
<p><a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="{FB}" rel="noopener">{e(t['social'][0])}</a> · <a href="{IG}" rel="noopener">{e(t['social'][1])}</a></p></div></section>
</main>""" + footer(t))


def legal(lang, kind):
    t, L = T[lang], LEGAL[lang]
    title, parts = L[kind]
    path = LANGS[lang][0] + "/" + kind + "/"
    body = "".join(f"<h2>{i + 1}. {e(h)}</h2><p>{e(p)}</p>" for i, (h, p) in enumerate(parts))
    return (head(t, f"{title} · {t['rights']}", t["desc"], path) + header(t, anchors=False) +
            f'<main class="legal"><h1>{e(title)}</h1><p class="upd">{L["updated"]}: {(UPDATED_PRIVACY if kind == "privacy" else UPDATED)[lang]}</p>{body}'
            f'<p style="margin-top:30px"><a class="btn" href="{wa(t["msg"])}">{WA_ICON}{e(t["wa_btn"])}</a></p></main>' + footer(t))


LASTMOD = "2026-12-21"


def llms():
    """/llms.txt for AI assistants (GEO): the same facts as the page, both languages, nothing more."""
    out = []
    for lang in ("en", "ar", "zh"):
        t = T[lang]
        out.append(f"# {t['title']}\n\n> {t['desc']}\n")
        out.append(f"{t['lead']}\n")
        out.append(f"## {t['svc_t']}\n" + "".join(f"- {h}: {d}\n" for h, d, _ in t["svc"]))
        out.append(f"## {t['how_t']}\n" + "".join(f"{i + 1}. {x}\n" for i, x in enumerate(t["how"])))
        out.append(f"## {t['inc_t']}\n" + "".join(f"- {t['yes_t']}: {x}\n" for x in t["yes"]) +
                   f"- {t['note']}\n")
        out.append(f"## {t['ship_t']}\n" + "".join(f"- {h}: {d}\n" for h, d in t["ship"]))
        out.append(f"## {t['faq_t']}\n" + "".join(f"- {q} {a}\n" for q, a in t["faq"]))
        out.append(f"## {t['contact_t']}\n- WhatsApp: https://wa.me/{WA} ({WA_SHOW})\n- Email: {EMAIL}\n- Facebook: {FB}\n"
                   f"- Instagram: {IG}\n- {SITE}{t['home']}\n- {t['loc_t']}: {t['loc']} ({MAP_URL})\n")
    return "\n".join(out)


def blocks(body):
    out = []
    for kind, x in body:
        if kind == "ol":     # numbers written into the line: list markers sit on the wrong side in Arabic
            out.append('<ol class="num">' + "".join(f"<li><b>{n + 1}.</b> {e(i)}</li>" for n, i in enumerate(x)) + "</ol>")
        elif kind == "ul":
            out.append("<ul>" + "".join(f"<li>{e(i)}</li>" for i in x) + "</ul>")
        else:
            out.append(f"<{kind}>{e(x)}</{kind}>")
    return "".join(out)


def article_page(lang, a):
    from articles import ARTICLES
    ARTICLES = [a for a in ARTICLES if not a.get('draft') or os.environ.get('NAYA_DRAFTS') == '1']
    t, A = T[lang], a[lang]
    pre = "" if lang == "ar" else "/en"
    path = f"{pre}/articles/{a['slug']}/"
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": A["title"], "description": A["desc"],
          "inLanguage": lang, "datePublished": a["date"], "dateModified": a["date"], "mainEntityOfPage": SITE + path,
          "image": SITE + f"/assets/og-{lang}.jpg", "author": {"@type": "Organization", "name": "Naya Shipping", "url": SITE + "/"},
          "publisher": {"@type": "Organization", "name": "Naya Shipping", "logo": {"@type": "ImageObject", "url": SITE + "/assets/logo-512.png"}}}
    more = "".join(f'<a href="{pre}/articles/{b["slug"]}/">{e(b[lang]["title"])}</a>' for b in ARTICLES if b is not a)
    return (head(t, f"{A['title']} | {t['rights']}", A["desc"], path, ld=ld) + header(t, anchors=False) +
            f'<main class="legal art"><p class="upd"><a href="{pre}/articles/">{e(t["articles"])}</a></p><h1>{e(A["title"])}</h1>'
            f'<p class="upd">{e(t["published"])}: {a["date"]}</p>{blocks(A["body"])}'
            f'<p style="margin-top:22px"><a class="btn" href="{wa(t["msg"])}">{WA_ICON}{e(t["wa_btn"])}</a></p>'
            f'<div class="more"><h3>{e(t["more_t"])}</h3>{more}</div></main>' + footer(t))


def articles_index(lang):
    from articles import ARTICLES
    ARTICLES = [a for a in ARTICLES if not a.get('draft') or os.environ.get('NAYA_DRAFTS') == '1']
    t = T[lang]
    pre = "" if lang == "ar" else "/en"
    items = "".join(f'<li><a href="{pre}/articles/{a["slug"]}/"><b>{e(a[lang]["title"])}</b><span>{e(a[lang]["desc"])}</span></a></li>'
                    for a in ARTICLES)
    return (head(t, f"{t['articles']} | {t['rights']}", t["articles_lead"], f"{pre}/articles/") + header(t, anchors=False) +
            f'<main class="legal art"><h1>{e(t["articles"])}</h1><p class="upd">{e(t["articles_lead"])}</p><ul class="arts">{items}</ul>'
            f'<p style="margin-top:26px"><a class="btn" href="{wa(t["msg"])}">{WA_ICON}{e(t["wa_btn"])}</a></p></main>' + footer(t))


def write(rel, text):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)
    return p


if __name__ == "__main__":
    write("index.html", home("ar"))
    write("en/index.html", home("en"))
    write("zh/index.html", home("zh"))
    write("saudi/index.html", home("sa"))
    for lang, pre in (("ar", ""), ("en", "en/"), ("zh", "zh/")):
        for kind in ("terms", "privacy"):
            write(f"{pre}{kind}/index.html", legal(lang, kind))
    sys.path.insert(0, str(pathlib.Path(__file__).parent))
    import shutil
    ARTICLES = []
    if ARTICLES_ON:
        from articles import ARTICLES
    ARTICLES = [a for a in ARTICLES if not a.get('draft') or os.environ.get('NAYA_DRAFTS') == '1']
    for pre in ("", "en/"):
        shutil.rmtree(ROOT / pre / "articles", ignore_errors=True)
    for lang, pre in (("ar", ""), ("en", "en/")):
        if ARTICLES:
            write(f"{pre}articles/index.html", articles_index(lang))
        for a in ARTICLES:
            write(f"{pre}articles/{a['slug']}/index.html", article_page(lang, a))
    t = T["ar"]
    write("404.html", head(t, "نايا للشحن", t["desc"], "/404.html", noindex=True) + header(t, anchors=False) +
          f'<main class="legal" style="text-align:center"><h1>الصفحة غير موجودة · Page not found</h1><p style="margin:18px 0"><a href="/">نايا للشحن</a> · <a href="/en/">Naya Shipping</a> · <a href="/zh/">中文</a></p>'
          f'<a class="btn" href="{wa(t["msg"])}">{WA_ICON}{e(t["wa_btn"])}</a></main>' + footer(t))
    urls = ["/", "/en/", "/zh/", SA_PATH, "/terms/", "/privacy/", "/en/terms/", "/en/privacy/", "/zh/terms/", "/zh/privacy/"] + (["/articles/", "/en/articles/"] if ARTICLES else [])
    for a in ARTICLES:
        urls += [f"/articles/{a['slug']}/", f"/en/articles/{a['slug']}/"]
    def alts(u):
        vs = hreflangs(u)
        return ("".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{x}"/>' for l, x in vs.items()) +
                f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{vs["ar"]}"/>')
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
          'xmlns:xhtml="http://www.w3.org/1999/xhtml">' +
          "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{LASTMOD}</lastmod>{alts(u)}</url>" for u in urls) + "</urlset>")
    bots = ("Googlebot", "Bingbot", "OAI-SearchBot", "ChatGPT-User", "GPTBot", "PerplexityBot", "ClaudeBot", "Claude-SearchBot",
            "Google-Extended", "Applebot", "Applebot-Extended")
    write("robots.txt", "".join(f"User-agent: {b}\n" for b in bots) + "Allow: /\n\nUser-agent: *\nAllow: /\n\n"
          f"Sitemap: {SITE}/sitemap.xml\n")
    write(f"{INDEXNOW_KEY}.txt", INDEXNOW_KEY)
    write("llms.txt", "\ufeff" + llms())     # UTF-8 mark: the server sends text/plain without a charset
    write("CNAME", "nayashipping.com\n")
    write(".nojekyll", "")
    print("built", sum(1 for _ in ROOT.rglob("*.html")), "pages")
