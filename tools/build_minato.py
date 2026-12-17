# 中規模サンプル「みなと印刷（架空）」の6ページを作るスクリプト。使い方: python3 tools/build_minato.py
# 共通のヘッダー・フッターを1か所で管理するため、ページはここから生成する。お知らせは minato/news.json を書き換えるだけで更新できる。
import os, html
OUT = os.path.join(os.path.dirname(__file__), '..', 'minato')
os.makedirs(OUT, exist_ok=True)
PAGES = [('index.html', 'トップ'), ('about.html', '会社案内'), ('service.html', 'サービス'), ('works.html', '制作実績'), ('news.html', 'お知らせ'), ('contact.html', 'お問い合わせ')]
DOTS = '<span class="dots" aria-hidden="true"><i class="c"></i><i class="m"></i><i class="y"></i><i class="k"></i></span>'

def page(fname, title, desc, body, scripts=''):
    nav = ''.join(f'<a href="{f}"{" aria-current=\"page\"" if f == fname else ""}>{n}</a>' for f, n in PAGES[1:])
    full_title = 'みなと印刷（架空のサンプルサイト）' if fname == 'index.html' else f'{title}｜みなと印刷（架空のサンプルサイト）'
    return f'''<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{full_title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Zen+Kaku+Gothic+New:wght@700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>
<div class="notice pad">これは制作実績用の<b>架空のサンプルサイト</b>です。実在の会社・人物・実績ではありません。</div>
<header class="top pad"><div class="in">
<a class="logo" href="index.html">{DOTS}みなと印刷</a>
<nav class="gnav" aria-label="メニュー">{nav}</nav>
</div></header>
<main>
{body}
</main>
<section class="band pad cta-band"><div class="in">
<p>印刷のこと、まずはお気軽にご相談ください。</p>
<a class="btn" href="contact.html">お問い合わせ・お見積もり</a>
</div></section>
<footer class="pad"><div class="in">
<a class="logo" href="index.html">{DOTS}みなと印刷</a>
<nav>{''.join(f'<a href="{f}">{n}</a>' for f, n in PAGES)}</nav>
<p>〒000-0000 ○○県○○市みなと町1-2-3（架空の住所）　TEL 000-0000-0000（架空）<br>© 2026 みなと印刷（架空のサンプルサイト）</p>
</div></footer>
{scripts}
<script>
(function(){{
  var reduce=matchMedia("(prefers-reduced-motion: reduce)").matches;
  document.documentElement.classList.add("js");
  var head=document.querySelector("header.top");
  addEventListener("scroll",function(){{head.classList.toggle("sc",scrollY>8)}},{{passive:true}});
  var els=[].slice.call(document.querySelectorAll(".sh,.svc,.work,.svc-row,.flow li,.news li,.narrow > *,.hero-ph,.cta-band .in,.phead h1"));
  els.forEach(function(e,i){{e.classList.add("rv");var p=e.parentElement;e.style.setProperty("--d",Math.min([].indexOf.call(p.children,e),5))}});
  if(reduce||!("IntersectionObserver" in window)){{els.forEach(function(e){{e.classList.add("in")}});return;}}
  var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add("in");io.unobserve(e.target)}}}})}},{{rootMargin:"0px 0px -8% 0px"}});
  els.forEach(function(e){{io.observe(e)}});
  var px=[].slice.call(document.querySelectorAll("[data-px]")),t=false;
  function f(){{var vh=innerHeight;px.forEach(function(el){{var b=el.parentElement.getBoundingClientRect();if(b.bottom<0||b.top>vh)return;var q=(b.top+b.height/2-vh/2)/vh;el.style.transform="translate3d(0,"+(q*-parseFloat(el.dataset.px))+"px,0) scale(1.12)"}});t=false}}
  addEventListener("scroll",function(){{if(!t){{t=true;requestAnimationFrame(f)}}}},{{passive:true}});f();
}})();
</script>
</body>
</html>
'''

def head(title, en):
    return f'<section class="phead pad"><img class="phead-bg" src="img/paper.jpg" alt="" aria-hidden="true"><div class="in"><span class="en">{en}</span><h1>{title}</h1></div></section>'

HERO_SVG = '''<svg class="hero-art" viewBox="0 0 420 320" role="img" aria-label="刷り上がったチラシと冊子、色の見本のイラスト">
<circle cx="250" cy="150" r="140" fill="#eef6fb"/>
<g transform="rotate(-10 150 170)"><rect x="70" y="80" width="150" height="200" rx="6" fill="#fff" stroke="#d7dce3" stroke-width="2"/>
<rect x="86" y="98" width="118" height="70" rx="4" fill="#00a0e9" opacity=".85"/><circle cx="170" cy="130" r="20" fill="#ffe100"/>
<rect x="86" y="182" width="90" height="10" rx="5" fill="#1b1d21"/><rect x="86" y="200" width="118" height="6" rx="3" fill="#cfd5dd"/><rect x="86" y="214" width="100" height="6" rx="3" fill="#cfd5dd"/>
<rect x="86" y="244" width="50" height="18" rx="9" fill="#e4007f"/></g>
<g transform="rotate(6 300 190)"><rect x="230" y="110" width="130" height="170" rx="6" fill="#1b1d21"/><rect x="244" y="126" width="102" height="60" rx="4" fill="#e4007f"/>
<rect x="244" y="200" width="70" height="8" rx="4" fill="#fff"/><rect x="244" y="216" width="102" height="5" rx="2.5" fill="#6b7280"/><rect x="244" y="228" width="86" height="5" rx="2.5" fill="#6b7280"/>
<path d="M230 116v158" stroke="#3a3f47" stroke-width="6"/></g>
<g transform="translate(300 40)"><circle cx="0" cy="0" r="14" fill="#00a0e9"/><circle cx="22" cy="0" r="14" fill="#e4007f" opacity=".9"/><circle cx="44" cy="0" r="14" fill="#ffe100"/><circle cx="66" cy="0" r="14" fill="#1b1d21"/></g>
<rect x="30" y="290" width="370" height="8" rx="4" fill="#d7dce3"/>
</svg>'''

def work_svg(bg, a, b):
    return f'<svg viewBox="0 0 300 200" aria-hidden="true"><rect width="300" height="200" fill="{bg}"/><rect x="90" y="30" width="120" height="150" rx="4" fill="#fff"/><rect x="102" y="44" width="96" height="56" rx="3" fill="{a}"/><circle cx="176" cy="72" r="14" fill="{b}"/><rect x="102" y="112" width="70" height="8" rx="4" fill="#1b1d21"/><rect x="102" y="128" width="96" height="5" rx="2.5" fill="#cfd5dd"/><rect x="102" y="140" width="80" height="5" rx="2.5" fill="#cfd5dd"/></svg>'

WORKS = [('飲食店のメニュー表', 'A4 両面・ラミネート加工', '#fdf2d0', '#e4007f', '#00a0e9'),
         ('学習塾の入塾案内パンフレット', 'A4 8ページ・中とじ', '#e3f3fb', '#00a0e9', '#ffe100'),
         ('地域イベントのポスター', 'B2・屋外用の耐水紙', '#fde3ef', '#1b1d21', '#e4007f'),
         ('美容室のショップカード', '名刺サイズ・厚手の紙', '#f1f1f1', '#e4007f', '#ffe100'),
         ('会社案内の冊子', 'A4 16ページ・無線とじ', '#e8eef5', '#1b1d21', '#00a0e9'),
         ('商店街のスタンプカード', '二つ折り・番号入り', '#fff6c7', '#00a0e9', '#e4007f')]
card = lambda w: f'<article class="work">{work_svg(w[2], w[3], w[4])}<div><h3>{w[0]}</h3><p>{w[1]}</p></div></article>'
works_cards = ''.join(card(w) for w in WORKS)
works_top = ''.join(card(w) for w in WORKS[:3])

SERVICES = [('名刺・ショップカード', '100枚 2,000円〜', '少ない枚数から、急ぎの依頼まで対応します。'),
            ('チラシ・ポスター', 'A4 1,000枚 8,000円〜', '新聞折込やポスティング用の大量印刷も。'),
            ('パンフレット・冊子', '見積もり', '会社案内や記念誌など、ページ数の多いものも。'),
            ('デザインのご相談', '5,000円〜', 'データがなくても大丈夫。文章と写真から作ります。')]

NEWS_SCRIPT = '<script src="news.js" defer></script>'

pages = {}
pages['index.html'] = page('index.html', 'トップ', '制作実績用の架空の印刷会社のサイトです。実在の会社ではありません。', f'''
<section class="hero pad"><div class="in">
<div>
<p class="kicker">{DOTS}創業40年の町の印刷屋</p>
<h1><span class="ph">想いを、</span><span class="ph">紙にのせて。</span></h1>
<p class="lead">名刺1箱から会社案内の冊子まで。デザインから印刷・加工まで社内で一貫して行うので、急ぎのご依頼にも対応できます。</p>
<a class="btn" href="contact.html">無料でお見積もり</a> <a class="btn ghost" href="works.html">制作実績を見る</a>
</div>
<div class="hero-ph"><div class="hero-main"><img data-px="50" src="img/press.jpg" alt="印刷機を操作する職人"></div><div class="hero-sub"><img src="img/cards.jpg" alt="刷り上がったカード"></div>{DOTS}</div>
</div></section>
<section class="band pad"><div class="in">
<div class="sh"><span class="en">SERVICE</span><h2>できること</h2></div>
<div class="grid4">{''.join(f'<div class="svc"><h3>{t}</h3><p class="price">{p}</p><p>{d}</p></div>' for t, p, d in SERVICES)}</div>
<p class="more"><a href="service.html">サービスの詳細を見る →</a></p>
</div></section>
<section class="band pad soft"><div class="in">
<div class="sh"><span class="en">NEWS</span><h2>お知らせ</h2></div>
<ul class="news" data-news="3"><li>読み込み中…</li></ul>
<p class="more"><a href="news.html">お知らせ一覧 →</a></p>
</div></section>
<section class="band pad"><div class="in">
<div class="sh"><span class="en">WORKS</span><h2>制作実績</h2></div>
<div class="works">{works_top}</div>
<p class="more"><a href="works.html">制作実績をもっと見る →</a></p>
</div></section>''', NEWS_SCRIPT)

pages['about.html'] = page('about.html', '会社案内', '架空の印刷会社「みなと印刷」の会社案内（サンプル）です。', head('会社案内', 'ABOUT') + '''
<section class="band pad"><div class="in narrow">
<figure class="about-ph"><img data-px="40" src="img/press2.jpg" alt="印刷機が並ぶ工場の様子"></figure>
<h2>ごあいさつ</h2>
<p>みなと印刷は、港町の小さな活版印刷所として始まりました。時代とともに機械は変わりましたが、「お客さまの想いを、まっすぐ紙にのせる」という姿勢は変わりません。名刺1箱のご注文でも、ていねいにお話をうかがいます。</p>
<p class="sign">代表取締役　港 一郎（架空の人物）</p>
<h2>会社概要</h2>
<div class="scroll"><table><tbody>
<tr><th>会社名</th><td>株式会社みなと印刷（架空）</td></tr>
<tr><th>所在地</th><td>〒000-0000 ○○県○○市みなと町1-2-3（架空の住所）</td></tr>
<tr><th>電話</th><td>000-0000-0000（架空）</td></tr>
<tr><th>創業</th><td>1986年</td></tr>
<tr><th>従業員数</th><td>12名</td></tr>
<tr><th>事業内容</th><td>商業印刷、デザイン制作、製本・加工</td></tr>
</tbody></table></div>
<h2>沿革</h2>
<ol class="hist">
<li><b>1986年</b>みなと町で活版印刷所として創業</li>
<li><b>2001年</b>オフセット印刷機を導入</li>
<li><b>2015年</b>デザイン部門を新設</li>
<li><b>2024年</b>小ロットのデジタル印刷に対応</li>
</ol>
<p class="note">※すべてサンプル用の架空の内容です</p>
</div></section>''')

pages['service.html'] = page('service.html', 'サービス', '架空の印刷会社「みなと印刷」のサービス紹介（サンプル）です。', head('サービス', 'SERVICE') + f'''
<section class="band pad"><div class="in">
{''.join(f'<div class="svc-row"><div><h2>{t}</h2><p>{d}</p></div><p class="price big">{p}</p></div>' for t, p, d in SERVICES)}
<p class="note">※価格は目安です（税込・サンプル用の内容）。紙の種類や部数によって変わります。</p>
</div></section>
<section class="band pad soft"><div class="in">
<div class="sh"><span class="en">FLOW</span><h2>ご注文の流れ</h2></div>
<ol class="flow"><li><b>ご相談</b>お電話かフォームで内容をお聞かせください。</li><li><b>お見積もり</b>1〜2営業日でお出しします。</li><li><b>デザイン・校正</b>仕上がりを確認していただきます。</li><li><b>印刷・納品</b>ご指定の場所へお届けします。</li></ol>
</div></section>''')

pages['works.html'] = page('works.html', '制作実績', '架空の印刷会社「みなと印刷」の制作実績（サンプル）です。', head('制作実績', 'WORKS') + f'''
<section class="band pad"><div class="in">
<div class="works">{works_cards}</div>
<p class="note">※イラストと内容はサンプルです</p>
</div></section>''')

pages['news.html'] = page('news.html', 'お知らせ', '架空の印刷会社「みなと印刷」のお知らせ一覧（サンプル）です。', head('お知らせ', 'NEWS') + '''
<section class="band pad"><div class="in narrow">
<ul class="news" data-news="all"><li>読み込み中…</li></ul>
<p class="note">お知らせは news.json というファイルを書き換えるだけで、この一覧とトップページに反映されます（更新しやすい作りの見本）。</p>
</div></section>''', NEWS_SCRIPT)

pages['contact.html'] = page('contact.html', 'お問い合わせ', '架空の印刷会社「みなと印刷」のお問い合わせフォーム（サンプル）です。', head('お問い合わせ', 'CONTACT') + '''
<section class="band pad"><div class="in narrow">
<p>お見積もりは無料です。2営業日以内にご連絡します。</p>
<form id="f" novalidate>
<div><label for="name">お名前<em>必須</em></label><input id="name" autocomplete="name"></div>
<div><label for="company">会社名・店名</label><input id="company" autocomplete="organization"></div>
<div><label for="email">メールアドレス<em>必須</em></label><input id="email" type="email" autocomplete="email"></div>
<div><label for="item">ご依頼の内容</label><select id="item"><option>名刺・ショップカード</option><option>チラシ・ポスター</option><option>パンフレット・冊子</option><option>デザインのみ</option><option>その他</option></select></div>
<div><label for="msg">ご要望（部数・サイズ・納期など）<em>必須</em></label><textarea id="msg" rows="5"></textarea></div>
<label class="agree"><input type="checkbox" id="agree"> 個人情報の取り扱いに同意します</label>
<button type="submit">確認して送信する</button>
<div id="result" aria-live="polite"></div>
</form>
</div></section>''', '''<script>
{
const f = document.getElementById('f');
f.addEventListener('submit', e => {
  e.preventDefault();
  f.querySelectorAll('.err').forEach(x => x.remove());
  let ok = true;
  const add = (el, m) => { ok = false; const p = document.createElement('p'); p.className = 'err'; p.textContent = m; el.after(p); };
  for (const [id, m] of [['name', 'お名前を入力してください'], ['email', 'メールアドレスを入力してください'], ['msg', 'ご要望を入力してください']]) {
    const el = document.getElementById(id);
    if (!el.value.trim()) add(el, m);
    else if (id === 'email' && !/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(el.value)) add(el, 'メールアドレスの形式を確認してください');
  }
  const ag = document.getElementById('agree');
  if (!ag.checked) add(ag.parentElement, '同意にチェックしてください');
  const r = document.getElementById('result'); r.innerHTML = '';
  if (ok) { const d = document.createElement('p'); d.className = 'done'; d.textContent = 'これはサンプルのため送信されません。実際のサイトでは、担当者にメールが届く仕組みにします。'; r.append(d); }
});
}
</script>''')

for f, h in pages.items():
    open(os.path.join(OUT, f), 'w', encoding='utf-8').write(h)
print('minato/ に', len(pages), 'ページを作成しました')
