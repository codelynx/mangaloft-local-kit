# チュートリアル：『月をかじったうさぎ』ができるまで

[English](TUTORIAL.md)（英語版は、以前の作例『A Little Rain』の手順です）

![完成したページ](examples/moon-rabbit/finished.jpg)

2026年12月27日に、Claude Code、Animagine XL 4.0、MangaLoft 1.4.0を使って作った5コマのページです。使ったのはM4 ProのMac miniで、顔の候補を描き始めてから完成まで1時間ほどでした。同じ手順でも絵は毎回変わります。ストーリーも自分のものに置き換えて読んでください。

ページは右から左に読みます。**入力する文**は、エージェントに送る文の例です。**裏側**には、エージェントが実行するコマンドを載せました。手作業で試したいとき以外は、読み飛ばして構いません。

作業は次の順に進み、1つ終わるごとにエージェントが確認を求めます。

| 手順 | できるもの | 確認すること |
|---|---|---|
| 1. ストーリー | `story.md` | どの話にするか |
| 2. キャラクターシート | `1-characters/sheet-1.png` | 顔と表情 |
| 3. 絵コンテ | `2-storyboard/storyboard-1.png` | 話の流れ、コマ割り、セリフ |
| 4. セリフなしのラフ | `3-panels/rough-1.png` | 絵だけで話がわかるか |
| 5. 仕上げの絵 | `4-final/` | 絵の出来 |
| 6. ページ | `5-page/` | MangaLoftで自分の手を入れる |

## はじめる前に

[INSTALL.ja.md](INSTALL.ja.md)の手順でインストールします。ComfyUIとMangaLoftを開いた状態で、キットのフォルダーから次のコマンドを実行し、**Ready**と表示されることを確認します。

    ./kit check

次に、漫画用の空のフォルダーを作り、そこでエージェントを起動します。Codexの場合は、アプリでこのフォルダーを開きます。

    mkdir -p ~/Documents/moon-rabbit && cd ~/Documents/moon-rabbit
    claude

キットは別の場所に置いたままで構いません。エージェントから「キットのフォルダーを読んでよいか」と聞かれたら、許可してください。

## 1. ストーリーを選ぶ

**入力する文**（`~/mangaloft-local-kit`は、キットを置いた場所に書き換えます）

```
~/mangaloft-local-kit/AGENTS.mdを読んで、1ページの漫画を一緒に作ってください。
このモデルに向いたストーリーを3つ提案して、私が選ぶまで待ってください。
コマの絵を描く前に、キャラクターシートと絵コンテを見せてください。
```

この作例の話は、次のとおりです。

1. お月見の夜。女の子は満月を見て上機嫌。隣のうさぎは、お団子をじっと見ている。
2. 女の子が気づく。お団子はあげない。
3. うさぎが月の前で、にやり。
4. 急に暗くなって「がぶっ」。
5. 月がかじられている。うさぎは口いっぱいで知らん顔。

登場するのは、赤い着物の女の子と白いうさぎだけです。形も色も違うので、見間違えることがありません。

**裏側：** `kit new`で、作品フォルダーの中身が用意されます。ストーリーと、確認が済んだ項目は`story.md`に残ります。別の日に続きを作るときも、このフォルダーでエージェントを起動すれば、続きから始められます。

## 2. 顔を選び、キャラクターシートを作る

![4人の候補](examples/moon-rabbit/faces.jpg)

選んだのは左から3番目の顔です。髪に余計な色がなく、ポニーテールの形もはっきりしています。

**入力する文**

```
3番目の顔にします。ほかの表情も描いて、キャラクターシートにまとめてください。
```

![キャラクターシート](examples/moon-rabbit/sheet.jpg)

このあと必要になる表情がそろっているか、同じ人に見えるかを確かめます。

キャラクターシートは、人が確認するためのものです。モデルはこの絵を見て描くわけではなく、毎回、次のような決まった言葉から描きます。

    1girl, solo, (black hair:1.3), high ponytail, brown eyes, plain red kimono

**裏側：** 同じシードで表情の言葉だけを変えると、顔が保たれやすくなります。

    kit draw --out 1-characters --name girl-surprised --size square --seeds 808 \
      --prompt "1girl, solo, (black hair:1.3), high ponytail, brown eyes, plain red kimono, portrait, surprised, wide-eyed, open mouth, looking at viewer, simple background, light gray background, anime coloring"
    kit sheet characters.json 1-characters/sheet-1.png

`kit`は、キットのフォルダーにある`kit`というファイルのことです。手で入力するときは、`~/mangaloft-local-kit/kit draw …`のように場所も書きます。

## 3. 絵コンテで話を確かめる

![絵コンテ](examples/moon-rabbit/storyboard.jpg)

モデルを使わずに描くので、1秒ほどでできます。直すなら、この段階が一番楽です。見るのは次の点です。

- 登場人物が、1コマ目に全員いるか
- 何が起きて、誰が驚いたのかがわかるか
- フキダシを置く場所があるか
- 最後のコマで、はっきり何かが変わっているか

**入力する文**

```
この絵コンテで進めてください。セリフもこのままでお願いします。
```

**裏側：** コマ割り、ポーズ、セリフは`storyboard.json`に書いてあります。この作例のファイルは[examples/moon-rabbit/storyboard.json](examples/moon-rabbit/storyboard.json)にあります。

    kit storyboard storyboard.json 2-storyboard/storyboard-1.png

## 4. セリフなしのラフで直す

コマごとに2枚ずつ描き、よいほうを選んで並べます。うさぎと月は別に描いて、あとから貼っています。

最初のラフでは、月が柵の手前に浮いているように見えました。

![左：柵の手前に見える月、右：空の奥に入れた月](examples/moon-rabbit/moon.jpg)

（左：柵の手前に見える月　右：空が広く写る構図に描き直し、月を奥に入れたもの）

**入力する文**

```
月の位置が不自然です。地平線の近くでもいいので、空に浮いて見えるようにしてください。
```

どう見えてほしいかを伝えれば十分です。直し方はエージェントに任せます。

話を知らない人にも見てもらいます。この作例では、別のエージェントに絵だけを見せました。オチは伝わりましたが、女の子が怒る理由がわからないことと、うさぎの体型が途中で変わることを指摘されました。そこで、2コマ目にお団子とうさぎを加え、うさぎの体型もそろえました。

![直したあとのラフ](examples/moon-rabbit/rough.jpg)

**裏側：** どの絵をどのコマに入れるかは、`page.json`に書いてあります。

    kit rough page.json 3-panels/rough-1.png

## 5. 仕上げの絵

貼り付けたものは、シールのように浮いて見えます。全体を軽く描き直すと、光や影がそろいます。

![左：貼り付けただけの絵、右：軽く描き直した絵](examples/moon-rabbit/blend.jpg)

（左：うさぎとお団子を貼り付けただけの絵　右：軽く描き直した絵）

描き直しで、余計なものが増えることもあります。2コマ目では、お団子の横に茶色いものが現れたので、そこだけを元の絵に戻しました。

**入力する文**

```
絵はこれでお願いします。MangaLoftでページを作ってください。B5、カラー、右から左に読む設定です。
セリフは、1コマ目「いい月だね」、2コマ目「お団子は だめ！」、4コマ目「えっ？」、5コマ目「そっち!?」です。
4コマ目には、擬音「がぶっ」を大きく入れてください。
```

セリフは、一字一句そのまま伝えます。

**裏側**

    kit rough page.json 4-final/rough-2.png 4-final/collages
    kit draw --from 4-final/collages/panel-2.png --strength 0.3 --out 4-final --name p2 --seeds 202 --prompt "…"
    kit patch 4-final/p2-202.png 4-final/collages/panel-2.png 4-final/p2-fixed.png --spot 830 765 60 85

`--prompt`には、貼り付けたうさぎやお団子も含めて、コマに写っているものを書きます。

## 6. MangaLoftで自分の手を入れる

できたページは、コマ、絵、フキダシ、文字が別々になっています。たとえば、次のようなことができます。

- 4コマ目の「がぶっ」を手描きの文字にする
- フキダシの位置や大きさを変える
- セリフを書き換える
- 絵の上からペンで描き足す

擬音を手で描くだけでも、ページの印象はかなり変わります。

## うまくいかないとき

| 症状 | 試すこと |
|---|---|
| 「ComfyUI isn't answering」と出る | ComfyUIを起動し、アドレスが表示されるまで待つ |
| 「ComfyUI refused the recipe」と出る | モデルのファイルがないか、名前が違います。`model.json`の`checkpoint`と見比べる |
| 「MangaLoft isn't answering」と出る | MangaLoftを開き、AIエージェントの接続を許可する |
| エージェントから接続できない | エージェントの安全機能が、Mac内のアドレスへの接続を止めていることがあります。許可を求められたら許可する |
| 「isn't empty. Start in a new folder.」と出る | `kit new`は空のフォルダーで使います。新しいフォルダーを作って、そこから始める |
| 「The background isn't plain white」と出る | `simple background, white background`を加えて描き直す。白い動物なら、緑の背景で描いて`kit cutout`に`--plain`を付ける |
| 絵が700 KBを超えている | `kit crop`を使う。コマの形に切り抜き、大きさも収まるように保存します |
| 別人に見える | [コツ](TIPS.ja.md)の「モデルが繰り返し描けるキャラクターにする」を読む |

ほかの作例：[『くしゃみの魔女』](examples/sneezing-witch/README.ja.md)では、同じ話を2回作り、失敗した版と直した版を並べています。
