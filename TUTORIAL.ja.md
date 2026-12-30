# チュートリアル：『最強の騎士』ができるまで

[English](TUTORIAL.md)

![完成したページ](examples/strongest-knight/finished-ja.jpg)

漬物の瓶のふたを開けられない騎士を描いた、6コマの漫画です。2026年12月29日に、Claude Code、FLUX.2 klein 4B、MangaLoftを使って作りました。使ったのはM4 Pro、メモリー64 GBのMac miniです。最初の顔を描き始めてから、日本語版と[英語版](examples/strongest-knight/finished.jpg)が完成するまで、3時間あまりかかりました。

同じように進めても絵は毎回変わるので、ご自分の物語に置き換えながら読み進めてください。

**このとおりに進めるには、[FLUX.2 klein](INSTALL.ja.md#flux2-kleinキャラクターを保てるモデル)が必要です。** Animagineだけの場合も手順は同じですが、一部のやり方が変わります。違いは[Animagineを使う場合](#animagineを使う場合)にまとめました。

**入力する文**は、エージェントに送る文の例です。**裏側**では、実際の制作で使ったコマンドを一部紹介します。エージェントの作業を知りたい方のための参考例です。制作途中で作ったファイルを使うため、掲載順に実行するだけでは同じページは作れません。

作業は次の順に進み、1つ終わるごとにエージェントが確認を求めます。

| 手順 | できるもの | 確認すること |
|---|---|---|
| 1. ストーリー | `story.md` | どの話にするか。カラーか白黒か、読む方向、使うモデル |
| 2. キャラクター | `1-characters/` | どんな人物で、どんな見た目か（1人ずつ） |
| 3. 絵コンテ | `2-storyboard/` | 話の流れ、コマ割り、ポーズ、セリフ |
| 4. コマの絵 | `3-panels/` | セリフなしで話がわかるか |
| 5. ページ | `4-page/` | 仕上がり。最後はMangaLoftで自分の手を入れる |

途中で「最後まで進めて」と伝えると、確認なしで完成まで進みます。

## はじめる前に

[INSTALL.ja.md](INSTALL.ja.md)の手順でインストールします。ComfyUIとMangaLoftを開いた状態で、キットのフォルダーから次のコマンドを実行し、**Ready**と表示されることを確認します。使える画像生成モデルの一覧も出ます。

    ./kit check

次に、漫画用の空のフォルダーを作り、そこでエージェントを起動します。Codexの場合は、アプリでこのフォルダーを開きます。

    mkdir -p ~/Documents/strongest-knight && cd ~/Documents/strongest-knight
    claude

キットは別の場所に置いたままで構いません。エージェントから「キットのフォルダーを読んでよいか」と聞かれたら、許可してください。

## 1. ストーリーを選ぶ

**入力する文**（`~/.mangaloft/local-production-kit`は、キットを置いた場所に書き換えます）

```
~/.mangaloft/local-production-kit/AGENTS.mdを読んで、1ページの漫画を一緒に作ってください。
このモデルに向いたストーリーを3つ提案して、私が選ぶまで待ってください。
```

この作例では次の話を選び、白黒、モデルはkleinに決めました。

1. 戦いに勝った大男の騎士が、のしのしと家に帰ってくる。戸口で小さなおばあさんが手を振っている。
2. 食卓で、漬物の瓶のふたが開かない。
3. 剣を使い、ハンマーまで持ち出すが、瓶はびくともしない。
4. おばあさんが瓶に手を伸ばす。
5. ポンッ。あっさり開いて、騎士はあぜんとする。
6. 女王に仕えるように、おばあさんの前にひざまずく。

オチはセリフがなくても伝わります。大きくて黒い騎士と、小さくて白いおばあさんなら、見間違えることもありません。騎士は全部のコマに出るので、顔と服を保てるkleinが合っています。

**裏側：** `kit new`で、作品フォルダーの中身が用意されます。ストーリーと、確認が済んだ項目は`story.md`に残ります。別の日に続きを作るときも、このフォルダーでエージェントを起動すれば、続きから始められます。

## 2. キャラクターを決める

1人ずつ決めていきます。ここでは、騎士を例にします。

**まず役者を選びます。** エージェントが、同じ白いTシャツを着た別々の人を6人ほど描きます。全員が同じ服を着ているので、顔立ちに注目して選べます。

![6人の役者](examples/strongest-knight/actors.jpg)

**入力する文**

```
Cにします。
```

合う人がいなければ、「別の6人を見せて」と頼みます。

**次に衣装を選びます。** 選んだ役者に、いろいろな格好をさせます。

![元の役者と、騎士の4つの案](examples/strongest-knight/costumes.jpg)

**入力する文**

```
Bにします。
```

「Bの鎧にDの毛皮のえり」のように組み合わせることもできます。白か黒の無地の服にすると、どのコマでも同じように描けます。

**最後にキャラクターシートを作ります。** 正面、横、後ろと、話に必要な表情を並べます。

![騎士のキャラクターシート](examples/strongest-knight/sheet.jpg)

どの絵も同じ人に見えるか、話に出てくる表情がそろっているかを確かめます。

**入力する文**

```
これでお願いします。次のキャラクターに進んでください。
```

**裏側：** どの絵も、選んだ絵を`--like`でモデルに見せて描いています。`kit`は、キットのフォルダーにある`kit`というファイルのことです。手で入力するときは、`~/.mangaloft/local-production-kit/kit draw …`のように場所も書きます。

    kit draw --model flux-2-klein-4b --like 1-characters/knight-actor-c-202-gray.png --size tall --out 1-characters --name knight-v2 --seeds 202 \
      --prompt "The same man from the reference image, now dressed as a giant black knight in plain solid black plate armor with thin white
      highlights, huge round shoulder plates, and a long plain white cape hanging from his shoulders down to his ankles. No helmet, bare head.
      Full body from head to shoes, standing straight, facing the viewer. Both arms hang down at his sides, empty hands. The whole figure is
      visible with space above and below. Keep his age of about 45, giant big round heavy body, chubby cheeks, bushy full black beard, thick
      black eyebrows, bulbous nose and curly black hair exactly as in the reference. Calm face. Black and white Japanese manga illustration,
      crisp ink lines, solid blacks, light grey screentone, no color, plain white background."
    kit gray 1-characters/knight-v2-202.png
    kit sheet characters.json 1-characters/knight-sheet-1.png Knight

`Keep`で始まる文は省かないでください。別の作品で省いてみたら、ふっくらした65歳のパン屋が、若くて細い別人になりました。顔、年齢、体型は言葉でも伝えます。

kleinで白黒の絵を描くと、わずかに色が残ります。`kit gray`は、その色を取り除くコマンドです。

## 3. 絵コンテで話を確かめる

![絵コンテ](examples/strongest-knight/storyboard.jpg)

決めたキャラクターを使って、モデルがページ全体を鉛筆のラフで描きます。セリフは右側のメモに書いてあります。フキダシは、あとでMangaLoftで付けます。

直したいところは、この段階で伝えてください。**kleinは、このラフをもとに仕上げの絵を描きます。** ポーズや距離だけでなく、表情もそのまま残ります。見るのは次の点です。

- 最初から最後まで、話が通じるか
- 登場人物が全員紹介されていて、出来事の理由がわかるか
- セリフを置く場所があるか
- 顔の表情が、話に合っているか

上の絵コンテは2回目の案です（セリフのメモは英語です）。1回目は騎士の髪が薄く、台所も現代風でした。それでもまだ、気になるところが3つありました。

**入力する文**

```
3コマ目：折れた剣が包丁に見えます。真っ二つに折れた長い剣にしてください。
4コマ目：おばあさんに怒っているように見えます。疲れ切った顔にしてください。
6コマ目：騎士の誓いのように、こぶしを胸に当ててください。
ほかはこのままで大丈夫です。
```

表情は一度で直りましたが、剣とポーズは変わりませんでした。そこでエージェントが、剣は小さなスクリプトで折り、ひざまずく騎士は1人だけ描いてからラフに重ねました。2回頼んでも直らないときは、別の方法で直すように頼んでみてください。

**裏側：** コマ割り、ポーズ、セリフは`storyboard.json`に書いてあります。描き直すのは、変えたコマだけです。

    kit storyboard storyboard.json 2-storyboard/storyboard-1.png --model flux-2-klein-4b

## 4. コマの絵を仕上げる

ラフとキャラクターの絵をkleinに見せて、仕上げの絵を描かせます。1コマに2〜3分かかります。

![左：ラフ、右：仕上げの絵](examples/strongest-knight/sketch-to-panel.jpg)

（左：ラフ　右：仕上げの絵）

描けたら、セリフなしのページに並べます。

![セリフなしのページ](examples/strongest-knight/rough.jpg)

**話を知らない人に見せて、** 各コマで何が起きているかを聞いてみてください。この作例では、直す前のページを別のエージェントに見せました。話もオチも伝わりましたが、1コマ目のおばあさんが、騎士ではなく自分の家の戸に手を振っていると言われました。そこで、騎士のほうを向かせました。

![左：戸に手を振っている、右：騎士に手を振っている](examples/strongest-knight/turned-around.jpg)

（左：直す前　右：直したあと）

直したのは、おばあさんのまわりだけです。コマ全体を描き直すと、別の場所におかしなところが出やすくなります。

**入力する文**

```
話の流れも絵もこれで大丈夫です。ページの仕上げに進んでください。
```

**裏側**

    kit draw --model flux-2-klein-4b --like 2-storyboard/edits/p4-tired-202.png 1-characters/knight-v2-202-gray.png \
      1-characters/granny-v1-202-gray.png --size wide --out 3-panels --name p4 --seeds 202 \
      --prompt "Redraw image 1 as a clean finished picture, with exactly the same poses, faces, feelings, framing and places. ..."
    kit rough page.json 3-panels/rough-1.png

プロンプトの全体は、[kleinのガイド](models/flux-2-klein-4b/GUIDE.md)（英語）にあります。

## 5. MangaLoftで自分の手を入れる

**入力する文**

```
MangaLoftでページを作ってください。用紙は「B5 同人誌」、白黒、右から左に読む設定です。
セリフはstory.mdのとおりにしてください。擬音は太く、大きくしてください。
```

セリフは`story.md`に書いてあるとおりに入ります。先に読み返しておいてください。

この作例では、先に英語版を左から右に読む向きで作りました。日本語版は、すべての絵を左右反転し、セリフを縦書きにしたものです。絵の中に文字がないので、反転しても不自然になりません。

できたページは、コマ、絵、フキダシ、文字が別々になっています。たとえば、次のようなことができます。

- フキダシの位置や大きさを変える
- セリフを書き換える
- 擬音を手描きの文字にする
- 絵の上からペンで描き足す

擬音を手で描くだけでも、ページの印象はかなり変わります。

最後に⌘Sで保存し、いったん書類を閉じてから開き直します。絵やフキダシ、文字が残っていて、編集できることを確かめてください。

## Animagineを使う場合

Animagineが読めるのは言葉だけです。ラフやキャラクターの絵を見て描くことはできません。

- **キャラクター：** 役者と衣装には分けず、6つほどの完成したデザインから選びます。シートに並ぶのは、おもに表情です。
- **コマの絵：** ラフの内容を言葉で説明し、コマごとに2枚ずつ描いて、よいほうを選びます。服や顔は、コマによって少し変わります。
- **2人以上が写るコマ：** 別々に描いて貼り付け、全体を軽く描き直します。

![左：貼り付けただけの絵、右：軽く描き直した絵](examples/moon-rabbit/blend.jpg)

（左：うさぎとお団子を貼り付けただけの絵　右：軽く描き直した絵）

登場人物が1人か、人と動物の話が向いています。[『月をかじったうさぎ』](examples/moon-rabbit/finished.jpg)と[『A Little Rain』](examples/a-little-rain/finished.jpg)は、Animagineで作ったページです。[コツ](TIPS.ja.md)も、おもにこのモデルについて書いています。

## うまくいかないとき

| 症状 | 試すこと |
|---|---|
| 「ComfyUI isn't answering」と出る | ComfyUIを起動し、アドレスが表示されるまで待つ |
| 「ComfyUI refused the recipe」と出る | モデルのファイルがないか、名前が違います。`./kit check --model モデル名`で、足りないファイルがわかります |
| 「MangaLoft isn't answering」と出る | MangaLoftを開き、AIエージェントの接続を許可する。MangaLoftを起動するたびに、この設定はオフに戻ります |
| エージェントから接続できない | エージェントの安全機能が、Mac内のアドレスへの接続を止めていることがあります。許可を求められたら許可する |
| 「No model chosen yet」と出る | キットのフォルダーで、`./kit use flux-2-klein-4b`のように使うモデルを一度登録する |
| どのモデルを使うか聞かれなかった | 「kleinを使って」と伝える |
| 「isn't empty. Start in a new folder.」と出る | `kit new`は空のフォルダーで使います。新しいフォルダーを作って、そこから始める |
| 仕上げの絵のポーズや表情がおかしい | 仕上げの絵ではなく、ラフのほうを直す |
| 「The background isn't plain white」と出る | `simple background, white background`を加えて描き直す。白い動物なら、緑の背景で描いて`kit cutout`に`--plain`を付ける |
| 絵が700 KBを超えている | `kit crop`を使う。コマの形に切り抜き、大きさも収まるように保存します |
| 別人に見える | kleinなら、決めたキャラクターの絵を`--like`で見せる。Animagineなら、[コツ](TIPS.ja.md)の「モデルが繰り返し描けるキャラクターにする」を読む |

ほかの作例：[『くしゃみの魔女』](examples/sneezing-witch/README.ja.md)では、同じ話を2回作り、失敗した版と直した版を並べています。
