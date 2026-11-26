import os

base = '/Users/nibaba/furniture-website'
pages_dir = f'{base}/pages/middleeast'
os.makedirs(pages_dir, exist_ok=True)

PH = '../assets/中东/placeholder.svg'  # 占位图，图纸整理好后替换

def head(title, desc):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} — SIMIER</title>
  <meta name="description" content="{desc}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Inter:wght@300;400;500;600&family=Noto+Serif+SC:wght@400;500;600;700&family=Noto+Sans+SC:wght@300;400;500;700&family=Playfair+Display:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Amiri:ital,wght@0,400;0,700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="../../css/style.css">
</head>
<body>'''

def header(active='中东家具'):
    return f'''  <header class="header header--scrolled" id="header">
    <div class="header__inner">
      <a href="../../index.html" class="header__logo">SIMIER</a>
      <nav class="header__nav" id="mainNav">
        <ul class="header__links">
          <li><a href="../seating.html" class="header__link" data-i18n="nav.products">Products</a></li>
          <li><a href="../about.html" class="header__link" data-i18n="nav.about">About</a></li>
          <li><a href="../sendayi.html" class="header__link" data-i18n="nav.sendayi">森怡大时</a></li>
          <li><a href="../middleeast.html" class="header__link header__link--active" data-i18n="nav.middleeast">中东家具</a></li>
          <li><a href="../factory.html" class="header__link" data-i18n="nav.factory">Factory</a></li>
          <li><a href="mailto:hello@simier.top" class="header__link" data-i18n="nav.contact" onclick="openChat();">Contact</a></li>
          <li><a href="../cart.html" class="header__link">Cart</a></li>
        </ul>
      </nav>
      <div class="header__actions">
        <button class="header__icon-btn" aria-label="Search"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="11" cy="11" r="8"/><path d="M21 21l-4.35-4.35"/></svg></button>
        <button class="header__icon-btn header__icon-btn--cart" aria-label="Cart" onclick="location.href='../cart.html'"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M6 2L3 6v14a2 2 0 002 2h14a2 2 0 002-2V6l-3-4z"/><line x1="3" y1="6" x2="21" y2="6"/><path d="M16 10a4 4 0 01-8 0"/></svg></button>
        <button class="header__menu-toggle" id="menuToggle" aria-label="Menu"><span></span><span></span></button>
      </div>
    </div>
  </header>
  <main>'''

def breadcrumb(parent, current):
    return f'''    <nav class="me-breadcrumb"><a href="../../index.html">SIMIER</a> &rsaquo; <a href="../middleeast.html">中东家具</a>{parent} &rsaquo; <span>{current}</span></nav>'''

def hero(img, eyebrow_key, title_html, sub_key):
    return f'''    <section class="me-hero">
      <div class="me-hero__bg" style="background-image:url('{img}')"></div>
      <div class="me-hero__overlay"></div>
      <div class="me-hero__content">
        <p class="me-hero__eyebrow" data-i18n="{eyebrow_key}">Middle East Collection</p>
        <h1 class="me-hero__title">{title_html}</h1>
        <p class="me-hero__sub" data-i18n="{sub_key}">Subtitle</p>
      </div>
    </section>'''

def section(alt=False, dark=False):
    c = ' me-section--alt' if alt else (' me-section--dark' if dark else '')
    return f'''    <section class="me-section{c}">
      <div class="container">'''

def section_end():
    return '      </div>\n    </section>\n'

def collection_card(link, name_key, desc_key):
    return f'''        <a href="{link}" class="me-collection" style="background-image:url('{PH}')">
          <div class="me-collection__overlay"></div>
          <div class="me-collection__content">
            <h3 data-i18n="{name_key}">Name</h3>
            <p data-i18n="{desc_key}">Description</p>
          </div>
        </a>'''

def product_card(name_key, desc_key):
    return f'''        <article class="me-product reveal">
          <div class="me-product__image" style="background-image:url('{PH}')"></div>
          <div class="me-product__info">
            <h3 data-i18n="{name_key}">Product</h3>
            <p data-i18n="{desc_key}">Description</p>
          </div>
        </article>'''

def cta(title_key, text_key, btn_key):
    return f'''    <section class="me-cta">
      <div class="container">
        <h3 class="me-cta__title" data-i18n="{title_key}">CTA Title</h3>
        <p class="me-cta__text" data-i18n="{text_key}">CTA text</p>
        <a href="mailto:hello@simier.top?subject=中东家具咨询" class="btn btn--primary" data-i18n="{btn_key}" onclick="openChat();">Contact</a>
      </div>
    </section>'''

def footer():
    return '''  </main>
  <footer class="footer">
    <div class="container">
      <div class="footer__grid">
        <div class="footer__brand"><a href="../../index.html" class="footer__logo">SIMIER</a><p class="footer__tagline" data-i18n="footer.tagline">Made with intention.<br>Crafted in our Guangdong workshop.</p><div class="footer__social"><a href="#">IG</a><a href="#">PI</a><a href="#">RED</a></div></div>
        <div class="footer__col"><h4 class="footer__heading">Products</h4><ul class="footer__links"><li><a href="../seating.html">Sofas &amp; Armchairs</a></li><li><a href="../dining.html">Dining</a></li><li><a href="../bedroom.html">Beds</a></li><li><a href="../storage.html">Storage &amp; Tables</a></li><li><a href="../sendayi.html">森怡大时</a></li><li><a href="../middleeast.html">中东家具</a></li></ul></div>
        <div class="footer__col"><h4 class="footer__heading">Company</h4><ul class="footer__links"><li><a href="../about.html">About</a></li><li><a href="../factory.html">Factory Tour</a></li><li><a href="../partners.html">Partners</a></li><li><a href="mailto:hello@simier.top">Contact</a></li></ul></div>
        <div class="footer__col"><h4 class="footer__heading">Support</h4><ul class="footer__links"><li><a href="mailto:hello@simier.top">Shipping &amp; Returns</a></li><li><a href="mailto:hello@simier.top">Care Guide</a></li><li><a href="mailto:hello@simier.top">Trade Program</a></li><li><a href="mailto:hello@simier.top">Custom Orders</a></li></ul></div>
      </div>
      <div class="footer__bottom"><p>&copy; 2026 Guangdong SIMIER Home Furnishing Co., Ltd. All rights reserved.</p><p class="footer__location">Foshan &mdash; South of France &mdash; California &mdash; Istanbul &mdash; Dubai</p></div>
    </div>
  </footer>
  <div class="chat-widget" id="chatWidget"><button class="chat-widget__bubble" id="chatBubble"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M21 15a2 2 0 01-2 2H7l-4 4V5a2 2 0 012-2h14a2 2 0 012 2z"/></svg></button><div class="chat-widget__panel" id="chatPanel"><div class="chat-widget__header"><span>SIMIER Assistant</span><button class="chat-widget__close" id="chatClose">&times;</button></div><div class="chat-widget__messages" id="chatMessages"><div class="chat-widget__msg chat-widget__msg--bot">Hi there. Ask me about our Middle East collection, materials, or custom orders.</div></div><form class="chat-widget__input" id="chatInputForm"><input type="text" id="chatInput" placeholder="Type your question&hellip;"><button type="submit"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><line x1="22" y1="2" x2="11" y2="13"/><polygon points="22 2 15 22 11 13 2 9 22 2"/></svg></button></form></div></div>
  <script src="../../js/main.js"></script><script src="../../js/cart.js"></script><script src="../../js/i18n.js"></script><script src="../../js/chat.js"></script>
</body>
</html>'''

# ============================================================
# 1. 主页面 middleeast.html
# ============================================================
main = head('中东家具 · The Levant Collection', 'SIMIER 中东家具系列 — Majlis客厅、餐厅、卧室、书房。千年待客之道，凝于木与铜之间。')
main += header()
main += '  <main>\n'
main += hero(PH, 'me.hero.eyebrow', 'A Thousand Years of Welcome<br>in Wood &amp; Brass', 'me.hero.sub')
main += section()
main += '''        <div class="me-section__header reveal">
          <p class="me-section__eyebrow" data-i18n="me.intro.eyebrow">The Middle East Collection</p>
          <h2 class="me-section__title" data-i18n="me.intro.title">Furniture shaped by hospitality,<br>crafted for the modern home.</h2>
        </div>
        <div class="me-section__body reveal">
          <p data-i18n="me.intro.p1">In the Levant and the Gulf, the home has always been a place of welcome. The majlis where guests are received. The long table where family gathers. The carved screen that filters the desert light. For a thousand years, Middle Eastern furniture has been built around a single idea: that a home exists to bring people together.</p>
          <p data-i18n="me.intro.p2">The SIMIER Middle East Collection carries that idea forward. Traditional mashrabiya lattice, hand-hammered brass, mother-of-pearl inlay, and eight-pointed geometry — reinterpreted through contemporary proportions and the same exacting craftsmanship we bring to every SIMIER piece.</p>
        </div>'''
main += section_end()
main += section(alt=True)
main += '''        <div class="me-section__header reveal">
          <p class="me-section__eyebrow" data-i18n="me.collections.eyebrow">Browse by Room</p>
          <h2 class="me-section__title" data-i18n="me.collections.title">Four Rooms. One Spirit.</h2>
        </div>
        <div class="me-collections reveal">
'''
main += collection_card('middleeast/majlis.html', 'me.cat.majlis', 'me.cat.majlis.desc')
main += collection_card('middleeast/dining.html', 'me.cat.dining', 'me.cat.dining.desc')
main += collection_card('middleeast/bedroom.html', 'me.cat.bedroom', 'me.cat.bedroom.desc')
main += collection_card('middleeast/study.html', 'me.cat.study', 'me.cat.study.desc')
main += '''        </div>'''
main += section_end()
main += cta('me.cta.title', 'me.cta.text', 'me.cta.btn')
main += footer()

# ============================================================
# 2-5. 四个系列页
# ============================================================
def series_page(fname, title, desc, eyebrow, hero_title, hero_sub, intro_eyebrow, intro_title, intro_p1, intro_p2, products):
    p = head(title, desc)
    p += header()
    p += '  <main>\n'
    p += breadcrumb('', title.split(' — ')[0])
    p += hero(PH, eyebrow, hero_title, hero_sub)
    p += section()
    p += f'''        <div class="me-section__header reveal">
          <p class="me-section__eyebrow" data-i18n="{intro_eyebrow}">The Collection</p>
          <h2 class="me-section__title" data-i18n="{intro_title}">Series Title</h2>
        </div>
        <div class="me-section__body reveal">
          <p data-i18n="{intro_p1}">Intro paragraph</p>
          <p data-i18n="{intro_p2}">Second paragraph</p>
        </div>'''
    p += section_end()
    p += section(alt=True)
    p += '''        <div class="me-section__header reveal">
          <p class="me-section__eyebrow">Featured Pieces</p>
          <h2 class="me-section__title" data-i18n="me.series.featured">The Range</h2>
        </div>
        <div class="me-products reveal">
'''
    for name_key, desc_key in products:
        p += product_card(name_key, desc_key)
    p += '''        </div>'''
    p += section_end()
    p += cta('me.cta.title', 'me.cta.text', 'me.cta.btn')
    p += footer()
    return p

majlis = series_page(
    'majlis.html', 'Majlis 客厅系列 · The Majlis Collection', 'Majlis 会客厅家具 — 阿拉伯待客传统，低座席、软榻、雕花屏风。',
    'me.majlis.hero.eyebrow', 'The Majlis<br>Where Guests Become Family', 'me.majlis.hero.sub',
    'me.majlis.intro.eyebrow', 'me.majlis.intro.title', 'me.majlis.intro.p1', 'me.majlis.intro.p2',
    [('me.majlis.p1.name', 'me.majlis.p1.desc'), ('me.majlis.p2.name', 'me.majlis.p2.desc'),
     ('me.majlis.p3.name', 'me.majlis.p3.desc'), ('me.majlis.p4.name', 'me.majlis.p4.desc')]
)

dining = series_page(
    'dining.html', '餐厅系列 · The Dining Collection', '中东餐厅家具 — 长桌、雕花餐椅、黄铜吊灯架。',
    'me.dining.hero.eyebrow', 'The Table Where<br>Everyone Is Welcome', 'me.dining.hero.sub',
    'me.dining.intro.eyebrow', 'me.dining.intro.title', 'me.dining.intro.p1', 'me.dining.intro.p2',
    [('me.dining.p1.name', 'me.dining.p1.desc'), ('me.dining.p2.name', 'me.dining.p2.desc'),
     ('me.dining.p3.name', 'me.dining.p3.desc'), ('me.dining.p4.name', 'me.dining.p4.desc')]
)

bedroom = series_page(
    'bedroom.html', '卧室系列 · The Bedroom Collection', '中东卧室家具 — 雕花床架、贝母镶嵌、几何屏风。',
    'me.bedroom.hero.eyebrow', 'Rest Beneath<br>Carved Cedar &amp; Silk', 'me.bedroom.hero.sub',
    'me.bedroom.intro.eyebrow', 'me.bedroom.intro.title', 'me.bedroom.intro.p1', 'me.bedroom.intro.p2',
    [('me.bedroom.p1.name', 'me.bedroom.p1.desc'), ('me.bedroom.p2.name', 'me.bedroom.p2.desc'),
     ('me.bedroom.p3.name', 'me.bedroom.p3.desc'), ('me.bedroom.p4.name', 'me.bedroom.p4.desc')]
)

study = series_page(
    'study.html', '书房系列 · The Study Collection', '中东书房家具 — 雕花书柜、几何镶嵌书桌、屏风。',
    'me.study.hero.eyebrow', 'A Quiet Room<br>for Great Thoughts', 'me.study.hero.sub',
    'me.study.intro.eyebrow', 'me.study.intro.title', 'me.study.intro.p1', 'me.study.intro.p2',
    [('me.study.p1.name', 'me.study.p1.desc'), ('me.study.p2.name', 'me.study.p2.desc'),
     ('me.study.p3.name', 'me.study.p3.desc'), ('me.study.p4.name', 'me.study.p4.desc')]
)

# ============================================================
# 6. materials.html
# ============================================================
materials = head('材料与工艺 · Materials & Craft', '中东家具材料与工艺 — 木雕、黄铜镶嵌、贝母、几何镂空、丝绸织物。')
materials += header()
materials += '  <main>\n'
materials += breadcrumb('', '材料与工艺')
materials += hero(PH, 'me.materials.hero.eyebrow', 'Materials &amp; Craft', 'me.materials.hero.sub')
for i in range(1, 5):
    materials += section(alt=(i % 2 == 0))
    materials += f'''        <div class="me-material reveal">
          <div class="me-material__image" style="background-image:url('{PH}')"></div>
          <div class="me-material__text">
            <h3 data-i18n="me.materials.m{i}_title">Material</h3>
            <p data-i18n="me.materials.m{i}_p1">Description</p>
            <p data-i18n="me.materials.m{i}_p2">Detail</p>
          </div>
        </div>'''
    materials += section_end()
materials += cta('me.cta.title', 'me.cta.text', 'me.cta.btn')
materials += footer()

# ============================================================
# 7. story.html
# ============================================================
story = head('品牌故事 · The Story', '中东家具品牌故事 — 千年待客之道，从大马士革到迪拜。')
story += header()
story += '  <main>\n'
story += breadcrumb('', '品牌故事')
story += hero(PH, 'me.story.hero.eyebrow', 'The Story of<br>a Thousand Welcomes', 'me.story.hero.sub')
story += section()
story += '''        <div class="me-section__header reveal">
          <p class="me-section__eyebrow" data-i18n="me.story.eyebrow">Why We Made This</p>
          <h2 class="me-section__title" data-i18n="me.story.title">Some traditions are too generous<br>to let disappear.</h2>
        </div>
        <div class="me-section__body reveal">
          <p data-i18n="me.story.p1">Paragraph one</p>
          <p data-i18n="me.story.p2">Paragraph two</p>
          <p data-i18n="me.story.p3">Paragraph three</p>
        </div>'''
story += section_end()
story += cta('me.cta.title', 'me.cta.text', 'me.cta.btn')
story += footer()

# ============================================================
# 写入
# ============================================================
files = {
    f'{base}/pages/middleeast.html': main,
    f'{pages_dir}/majlis.html': majlis,
    f'{pages_dir}/dining.html': dining,
    f'{pages_dir}/bedroom.html': bedroom,
    f'{pages_dir}/study.html': study,
    f'{pages_dir}/materials.html': materials,
    f'{pages_dir}/story.html': story,
}
for path, content in files.items():
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'✓ {os.path.relpath(path, base)} ({content.count(chr(10))} lines)')
print(f'\n共 {len(files)} 个页面生成完毕')
