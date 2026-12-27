# チュートリアル：『A Little Rain』ができるまで

[English](TUTORIAL.md)

![完成したページ](examples/a-little-rain/finished.jpg)

2026年12月26日に、Codex、Animagine XL 4.0、MangaLoft 1.4.0を使って作った5コマのページです。使ったのはM4 ProのMac miniで、顔の候補を描き始めてから完成まで2時間弱でした。人は候補を選んで感想を伝え、残りの作業はエージェントが行いました。同じ手順でも絵は毎回変わります。ストーリーも自分のものに置き換えて読んでください。

ページは右から左に読みます。**入力する文**は、エージェントに送る文です（実際のやり取りは英語でした）。**裏側**には、エージェントが実行するコマンドを載せました。手作業で試したいとき以外は、読み飛ばして構いません。

## はじめる前に

[INSTALL.ja.md](INSTALL.ja.md)の手順でインストールします。ComfyUIとMangaLoftを開いた状態で、キットのフォルダーから次のコマンドを実行し、**Ready**と表示されることを確認します。

    python3 scripts/check.py

## 1. ストーリーを選ぶ

**入力する文**

```
AGENTS.mdを読んで、1ページの漫画を一緒に作ってください。
このモデルに向いたストーリーを3つ提案して、私が選ぶまで待ってください。
仕上げの絵を描く前に、セリフなしのラフを見せてください。
```

3つの案から、女の子と子猫と雨雲の話を選びました。元の案では子猫が途中で急に出てくるので、1コマ目から描いてもらうことにしました。

```
2番でお願いします。子猫は1コマ目から、遠くに小さく描いてください。
```

コマごとの内容です。

1. 女の子がひとりで座っている。頭の上にだけ小さな雨雲。道の向こうに子猫。
2. 子猫が長靴のそばまで歩いてくる。
3. 子猫が飛びつき、女の子は驚く。
4. 子猫は腕の中で眠り、女の子がほほえむ。
5. 雨がやみ、女の子は虹を見上げる。

## 2. 顔を選ぶ

![4人の候補](examples/a-little-rain/faces.jpg)

**入力する文**

```
Cにします。セリフなしのラフに進んでください。
```

Cは寂しそうな表情で、髪に余計な色がなく、ページを読み進める向きと同じ左を向いています。Bは髪に灰色の筋があります。こういう乱れは、あとのコマでもまた出やすいので避けました。女の子の指定には、毎回次の言葉を使っています。

    1girl, solo, (black hair:1.3), bob cut, plain yellow raincoat, hood down

**裏側**

    python3 scripts/draw.py --out ../a-little-rain/portraits --name girl --size square --seeds 202 505 708 913 \
      --prompt "1girl, solo, (black hair:1.3), bob cut, plain yellow raincoat, hood down, portrait, three-quarter view, pensive, looking down, park bench, soft overcast light, pale green trees, anime coloring"

笑顔と驚いた顔も、選ぶ前に見せてもらえばよかったところです。

## 3. セリフなしのラフを読む

![ラフ](examples/a-little-rain/rough.jpg)

あらすじを隠して、絵だけで話がわかるか確かめます。話を知らない人に見てもらえれば、そのほうが確実です。

このラフは話の流れは追えましたが、直したい点が4つありました。最後のコマでも女の子が寂しそうなこと、驚いた顔が見えないこと、髪が黒く塗りつぶされていること、雲と虹がシールを貼ったように見えることです。

**入力する文**

```
話の流れはわかりました。次の点を直して、仕上げの絵に進んでください。
- 5コマ目：虹を見上げてほほえむ表情にして、公園も明るくする。1コマ目の寂しいポーズは使わない。
- 3コマ目：驚いた顔がはっきり見えるようにする。
- 髪：やわらかいツヤのある自然な黒髪。黒く塗るのではなく、描き直す。
- 雲、雨、虹：ほかの絵と同じ塗りにする。
子猫の縞模様は、少し違っていても構いません。
MangaLoftでページを作る前に、仕上げの絵を見せてください。
```

**裏側：** どの絵をどこに置くかは`page.json`に書き、`scripts/rough.py`でページの画像にします。`examples/sneezing-witch/page.json`をコピーして書き換えるのが簡単です。

## 4. 仕上げの絵

子猫は白い背景で単独で描き、女の子の絵に貼り付けてから、全体を軽く描き直しています。

![左から：単独で描いた子猫、切り抜いて貼った状態、軽く描き直した絵](examples/a-little-rain/paste-and-redraw.jpg)

（左：白い背景で描いた子猫　中央：切り抜いて貼り付けたところ　右：軽く描き直した絵）

**裏側**

    python3 scripts/draw.py --out ../a-little-rain/tests --name walking --size square --seeds 505 708 \
      --prompt "no humans, solo, orange tabby kitten, white chest, walking, tail up, side view, simple background, white background, full body, anime coloring"
    uv run scripts/cutout.py ../a-little-rain/tests/walking-708.png ../a-little-rain/tests/walking-cut.png
    uv run scripts/rough.py ../a-little-rain/page.json ../a-little-rain/rough-2.png ../a-little-rain/collages
    python3 scripts/draw.py --from ../a-little-rain/collages/panel-2.png --strength 0.33 --out ../a-little-rain/final --name p2 --seeds 505 \
      --prompt "lower body, feet, black rubber rain boots, yellow raincoat, orange tabby kitten, white chest, walking, side view, puddles, reflective wet ground, rain, park, anime coloring"

このときの描き直しは、Codexが自分で書いたスクリプトで行いました。同じことができる`--from`を、あとからキットに追加しています。

絵が届いたら、話が伝わりにくくなるところがないかを1枚ずつ見ます。3コマ目に黄色い切れ端のような形があったので消してもらい、ほかはそのままにしました。

## 5. MangaLoftでページを作る

**入力する文**

```
絵はこれでお願いします。1点だけ、3コマ目の子猫の上にある黄色い形を消してください。
そのあと、MangaLoftでページを作ってください。B5、カラー、右から左に読む設定です。
絵はコマごとに別のオブジェクトとして入れ、あとで動かせるようにしてください。
セリフはなしです。擬音だけ、編集できる文字で小さく入れてください。1コマ目に「しとしと」、3コマ目に「ぴょん」。
完成したページを見せてください。
```

セリフを入れる場合は、誰が何を言うかを一字一句そのまま伝えます。

## 6. 自分で手を入れる

できたページをMangaLoftで開くと、コマ、絵、文字を別々に選べます。コマの中で絵をずらす、擬音を大きくする、上からペンで描き足す、といったことができます。描き文字は、手で描くとページの印象がかなり変わります。

## うまくいかないとき

| 症状 | 試すこと |
|---|---|
| 「ComfyUI isn't answering」と出る | ComfyUIを起動し、アドレスが表示されるまで待つ |
| 「ComfyUI refused the recipe」と出る | モデルのファイルがないか、名前が違います。`model.json`の`checkpoint`と見比べる |
| 「MangaLoft isn't answering」と出る | MangaLoftを開き、AIエージェントの接続を許可する |
| エージェントから接続できない | エージェントの安全機能が、Mac内のアドレスへの接続を止めていることがあります。許可を求められたら許可する |
| 「The background isn't plain white」と出る | `simple background, white background`を加えて描き直す |
| 絵が700 KBを超えている | JPEGで保存する |
| 別人に見える | [コツ](TIPS.ja.md)の「モデルが繰り返し描けるキャラクターにする」を読む |
