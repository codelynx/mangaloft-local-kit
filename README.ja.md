# MangaLoft Local Kit（実験版）

[English](README.md)

自分のMacで動く画像生成モデルとAIエージェント、[MangaLoft](https://mangaloft.org)を使って、1ページの漫画を作るためのキットです。

- **AIエージェント**（Codex、Claude Codeなど）がページの構成を考え、スクリプトを実行します。
- **画像生成モデル**がComfyUIを通して絵を描きます。絵はMacの中で生成されます。
- **MangaLoft**でコマ、絵、フキダシ、文字を組み立てます。それぞれ別のオブジェクトなので、あとから編集できます。

試すためのキットなので、うまくいかないこともあります。ChatGPTで手軽に作りたい場合は、[MangaLoft Production Kit](https://github.com/codelynx/mangaloft-production-kit)をどうぞ。

## 必要なもの

準備はエージェントに頼めます。例：「このキットのSETUP.mdを読んで、このMacに準備してください。ダウンロードの前には毎回確認してください。」
自分でインストールする場合の手順は[INSTALL.ja.md](INSTALL.ja.md)にあります。

| | 動作を確認した環境 |
|---|---|
| Appleシリコン搭載のMac | Animagineの場合、M4 Pro・64 GBで1枚約90秒。M1 Max・32 GBで1枚約75秒（ほかのアプリの動作は重くなりませんでした）。**16 GB以下は未確認で、厳しいかもしれません** |
| [ComfyUI](https://github.com/comfyanonymous/ComfyUI) | 0.34.0、0.50.0 |
| 画像生成モデル（1つか2つ、6〜22 GB。[選び方](INSTALL.ja.md#3-画像生成モデル)） | [Anima Turbo](https://huggingface.co/circlestone-labs/Anima)と試験的な追加機能の組み合わせをお勧めします（白黒の場合）。服と髪型がコマごとに変わりにくくなります。[FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)、Animaだけ、[Animagine XL 4.0](https://huggingface.co/cagliostrolab/animagine-xl-4.0)でも作れます。**Animaの利用は非商用に限られます。** kleinはメモリー64 GBのMacのみ、Animaは32 GBのMacでも確認 |
| MangaLoft（Mac版） | 1.4.0。設定でAIエージェントの接続を許可しておきます |
| [uv](https://docs.astral.sh/uv/)とPython 3 | スクリプトの実行に使います |
| AIエージェント | ファイルを読み、コマンドを実行できるもの。試したものは[HARNESSES.md](HARNESSES.md)（英語）にあります |

![『最強の騎士』](examples/strongest-knight/finished-ja.jpg)

## 最初の1ページを作る

上のページができるまでを[チュートリアル](TUTORIAL.ja.md)で紹介しています。避けたほうがよいことは[コツ](TIPS.ja.md)にまとめました。

漫画用の空のフォルダーを作り、そこでエージェントを起動します。

```
mkdir -p ~/Documents/my-first-manga && cd ~/Documents/my-first-manga
claude
```

Codexの場合は、アプリでこのフォルダーを開きます。続けて次の文を貼り付けます。`~/.mangaloft/local-production-kit`は、キットを置いた場所に書き換えてください。

```
~/.mangaloft/local-production-kit/AGENTS.mdを読んで、1ページの漫画を一緒に作ってください。
このモデルに向いたストーリーを3つ提案して、私が選ぶまで待ってください。
コマの絵を描く前に、キャラクターと絵コンテを見せてください。
```

ストーリー、キャラクター、絵コンテ、セリフなしのページの順に、1つずつ確認しながら進めます。最後にMangaLoftで自分の手を入れて完成です。

## 作品フォルダーの中身

中身はエージェントが`kit new`で用意します。キットは別の場所に置いたままで、変更しません。続きを作るときは、このフォルダーを開くだけです。キットの場所と、どこまで進んだかがわかるようになっています。

```
my-first-manga/
  AGENTS.md         エージェント用の案内。キットの場所が書いてある（CLAUDE.mdも同じ）
  story.md          ストーリー、セリフ、確認が済んだ項目
  characters.json   キャラクターごとの人物像、決まった言葉、選んだ絵
  storyboard.json   コマ割り、ポーズ、セリフ
  page.json         どの絵をどのコマに入れるか
  1-characters/     オーディション、衣装、1人ずつのシート
  2-storyboard/     絵コンテ
  3-panels/         仕上げた絵と、セリフなしのページ
  4-page/           MangaLoftの書類
  scripts/          この作品のためだけに書いたスクリプト
```

絵と同じ名前の`.json`には、描いたときの設定が残ります。同じ絵をもう一度描くときに使えます。

## 自分用に変える

- **モデルの設定を変える：** `models/<モデル名>/model.json`を編集します。プログラミングは不要です。
- **モデルを追加する：** `models/_template`をコピーして、`model.json`、`workflow.json`、`GUIDE.md`を書きます。
- **エージェントの進め方を変える：** `AGENTS.md`を編集します。普通のテキストで、日本語に書き換えても構いません。
- **大きく作り変える：** フォークして自由に使ってください。

`examples/strongest-knight`はチュートリアルのページ、`examples/lighthouse-letter`は2人が出てくる別のページで、どちらもFLUX.2 kleinで描きました。`examples/moon-rabbit`と`examples/a-little-rain`はAnimagineで描いたページです。[『くしゃみの魔女』](examples/sneezing-witch/README.ja.md)では、同じ話を2回作り、失敗した版と直した版を並べています。

## ライセンス

スクリプトと設定ファイルはMIT、説明書と作例はCC BY 4.0です。詳しくは[LICENSE.md](LICENSE.md)（英語）をご覧ください。
