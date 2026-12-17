# Web制作 ポートフォリオ

- `public/` … 公開するファイル（トップの一覧と、架空のサンプル3本）
- 元ファイルはルートの index.html と cafe/ koumuten/ pilates/。編集したら public/ にコピーする
- サンプルはすべて架空のお店・会社。実在の名前・住所・電話番号を使わない
- 中規模サンプル minato/ は tools/build_minato.py で生成する（共通のヘッダー・フッターを1か所で管理）。お知らせは minato/news.json を書き換えるだけ
- 制作受付用LP（ふじ｜Web制作）は lp/ に置く。Cloudflare では別のアプリ（fuji-web）として、ルートディレクトリ lp で公開する。ポートフォリオ（クラウドワークスに載せるURL）からはリンクしない
