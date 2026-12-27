# MangaLoft Local Kit（実験版）

[English](README.md)

自分のMacで動く画像生成モデルとAIエージェント、[MangaLoft](https://mangaloft.org)を使って、1ページの漫画を作るためのキットです。

- **AIエージェント**（Codex、Claude Codeなど）がページの構成を考え、スクリプトを実行します。
- **画像生成モデル**がComfyUIを通して絵を描きます。絵はMacの中で生成されます。
- **MangaLoft**でコマ、絵、フキダシ、文字を組み立てます。それぞれ別のオブジェクトなので、あとから編集できます。

試すためのキットなので、うまくいかないこともあります。ChatGPTで手軽に作りたい場合は、[MangaLoft Production Kit](https://github.com/codelynx/mangaloft-production-kit)をどうぞ。

## 必要なもの

インストールの手順は[INSTALL.ja.md](INSTALL.ja.md)にあります。

| | 動作を確認した環境 |
|---|---|
| Appleシリコン搭載のMac | M4 Pro・64 GBで1枚約90秒。M1 Max・32 GBで1枚約75秒（ほかのアプリの動作は重くなりませんでした）。**16 GB以下は未確認で、厳しいかもしれません** |
| [ComfyUI](https://github.com/comfyanonymous/ComfyUI) | 0.34.0、0.50.0 |
| 画像生成モデル | [Animagine XL 4.0](https://huggingface.co/cagliostrolab/animagine-xl-4.0)の「opt」ファイル（6.9 GB） |
| MangaLoft（Mac版） | 1.4.0。設定でAIエージェントの接続を許可しておきます |
| [uv](https://docs.astral.sh/uv/)とPython 3 | スクリプトの実行に使います |
| AIエージェント | ファイルを読み、コマンドを実行できるもの。試したものは[HARNESSES.md](HARNESSES.md)（英語）にあります |

![A Little Rain](examples/a-little-rain/finished.jpg)

## 最初の1ページを作る

上のページができるまでを[チュートリアル](TUTORIAL.ja.md)で紹介しています。避けたほうがよいことは[コツ](TIPS.ja.md)にまとめました。

このフォルダーをエージェントで開き、次の文を貼り付けます。

```
AGENTS.mdを読んで、1ページの漫画を一緒に作ってください。
このモデルに向いたストーリーを3つ提案して、私が選ぶまで待ってください。
仕上げの絵を描く前に、セリフなしのラフを見せてください。
```

## 自分用に変える

- **モデルの設定を変える：** `models/<モデル名>/model.json`を編集します。プログラミングは不要です。
- **モデルを追加する：** `models/_template`をコピーして、`model.json`、`workflow.json`、`GUIDE.md`を書きます。
- **エージェントの進め方を変える：** `AGENTS.md`を編集します。普通のテキストで、日本語に書き換えても構いません。
- **大きく作り変える：** フォークして自由に使ってください。

`examples/a-little-rain`は完成したページの例です。[『くしゃみの魔女』](examples/sneezing-witch/README.ja.md)では、同じ話を2回作り、失敗した版と直した版を並べています。

## ライセンス

スクリプトと設定ファイルはMIT、説明書と作例はCC BY 4.0です。詳しくは[LICENSE.md](LICENSE.md)（英語）をご覧ください。
