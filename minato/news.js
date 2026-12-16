// お知らせを news.json から読み込んで表示する。お知らせを増やすときは news.json に1行足すだけでよい。
{
  const lists = document.querySelectorAll('[data-news]');
  if (lists.length) {
    fetch('news.json').then(r => r.json()).then(items => {
      items.sort((a, b) => b.date.localeCompare(a.date));
      for (const ul of lists) {
        const n = ul.dataset.news === 'all' ? items.length : Number(ul.dataset.news);
        ul.replaceChildren(...items.slice(0, n).map(it => {
          const li = document.createElement('li');
          const t = document.createElement('time');
          t.dateTime = it.date; t.textContent = it.date.replaceAll('-', '.');
          const s = document.createElement('span'); s.textContent = it.title;
          li.append(t, s); return li;
        }));
      }
    }).catch(() => { for (const ul of lists) ul.innerHTML = '<li>お知らせを読み込めませんでした。</li>'; });
  }
}
