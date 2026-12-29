# インストール

[English](INSTALL.md)

Appleシリコン（M1以降）を搭載したMacが対象です。空き容量は約10 GB必要です（画像生成モデルが約7 GB、ComfyUIが約2 GB）。30分ほどかかりますが、ほとんどはモデルのダウンロード待ちです。

> **2026年12月26日に確認：** Appleの開発ツールとHomebrewが入っているMacBook Pro（M1 Max、32 GB）で、問題なくインストールできました。買ったばかりのMacでは試していません。うまくいかない手順があれば、教えていただけると助かります。

コマンドを自分でターミナルに入力しても、エージェントに頼んでも構いません。頼む場合の例：「SETUP.mdを読んで、足りないものをインストールしてください。ダウンロードの前には毎回確認してください。」

**ターミナルが初めての方へ：** ⌘＋スペースキーを押し、「ターミナル」と入力してReturnキーを押すと開きます。コマンドは1つの枠ごとに貼り付けてReturnキーを押します。末尾が`%`の行がもう一度表示されたら終わりです。フォルダーに移動するには、`cd `（最後に半角スペース）と入力し、Finderからフォルダーをウインドウにドラッグして、Returnキーを押します。

## 1. ツール

`git`と`python3`は、Appleのコマンドラインツールに含まれています。入っていない場合は、次のコマンドでインストーラーが開きます。

    xcode-select --install

[uv](https://docs.astral.sh/uv/getting-started/installation/)は、キットのPythonスクリプトを動かすツールです。

    curl -LsSf https://astral.sh/uv/install.sh | sh

終わったら、ターミナルを一度閉じて開き直します。

## 2. ComfyUI

画像生成モデルを動かすソフトです。

    git clone --depth 1 https://github.com/Comfy-Org/ComfyUI.git ~/ComfyUI
    cd ~/ComfyUI
    uv venv --python 3.12
    uv pip install torch torchvision torchaudio
    uv pip install -r requirements.txt

絵を描くときは、毎回次のコマンドで起動します。

    cd ~/ComfyUI && .venv/bin/python main.py

最初の起動には1分ほどかかります。黄色い警告が出ますが、「assuming Nvidia」と書かれたものも含めて、そのままで大丈夫です。<http://127.0.0.1:8188>を開くよう表示されたら準備完了です。

**このウインドウは開いたままにして、続きは新しいウインドウ（⌘N）で行います。** ComfyUIが動いているウインドウでは、ほかのコマンドは実行できません。終了するには、そのウインドウでControl＋Cを押します。Macを再起動したあとは、同じコマンドでもう一度起動してください。

*普通のアプリを使いたい場合：* [Comfy Desktop](https://docs.comfy.org/installation/desktop/macos)のほうが簡単にインストールできますが、このキットではまだ試していません。アドレスが`http://127.0.0.1:8188`以外のときは、`draw.py`と`check.py`に`--server アドレス`を付けてください。

## 3. 画像生成モデル

先に[モデルのページ](https://huggingface.co/cagliostrolab/animagine-xl-4.0)とライセンスを読んでください。ダウンロードするのは`animagine-xl-4.0-opt.safetensors`（6.94 GB）の1ファイルだけです。モデルのページの**Files**タブからでも、次のコマンドでもダウンロードできます。

    curl -L -C - -o ~/ComfyUI/models/checkpoints/animagine-xl-4.0-opt.safetensors.part \
      https://huggingface.co/cagliostrolab/animagine-xl-4.0/resolve/main/animagine-xl-4.0-opt.safetensors

保存先は`~/ComfyUI/models/checkpoints`です。15分以上かかるので、その間Macをスリープさせないでください。途中で止まったら、同じコマンドをもう一度実行すると続きから再開します。ファイルが壊れていないかは、次のコマンドで確認できます。

    shasum -a 256 ~/ComfyUI/models/checkpoints/animagine-xl-4.0-opt.safetensors.part

結果が`6327eca98bfb6538`で始まっていれば正常です。最後に、ファイル名の`.part`を外します。外すまでComfyUIには見えないので、途中のファイルを使ってしまうことはありません。

    cd ~/ComfyUI/models/checkpoints && mv -n animagine-xl-4.0-opt.safetensors.part animagine-xl-4.0-opt.safetensors

### 任意：キャラクターを保てる2つ目のモデル

[FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)は、キャラクターの絵を見て、同じ人物を別のポーズや場所で描けます（[ガイド](models/flux-2-klein-4b/GUIDE.md)は英語）。ファイルは3つで、空き容量がさらに16 GB必要です。

| ファイル | サイズ | 入手先 | 保存先（`~/ComfyUI/models/`の中） | SHA-256の先頭 |
|---|---|---|---|---|
| `flux-2-klein-4b.safetensors` | 7.75 GB | [モデルのページ](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/tree/main) | `diffusion_models` | `ec3d4e733a771f61` |
| `qwen_3_4b.safetensors` | 8.04 GB | [Comfy-Org](https://huggingface.co/Comfy-Org/flux2-klein-4B/tree/main/split_files/text_encoders) | `text_encoders` | `6c671498573ac2f7` |
| `flux2-vae.safetensors` | 0.34 GB | [Comfy-Org](https://huggingface.co/Comfy-Org/flux2-klein-4B/tree/main/split_files/vae) | `vae` | `868fe7b343cc8f3a` |

それぞれ`shasum -a 256`で確認し、ComfyUIを再起動してから`./kit check --model flux-2-klein-4b`を実行します。

### 任意：白黒のペン画が得意な、速いモデル

[Anima Turbo](https://huggingface.co/circlestone-labs/Anima)は、線の強い白黒の漫画を、Animagineの約半分の時間で描けます（[ガイド](models/anima-turbo/GUIDE.md)は英語）。**先にライセンスを確認してください。モデルを使えるのは非商用の目的に限られます。** 描いた絵は販売もできるとされています。ファイルは3つで、空き容量が5.6 GB必要です。

| ファイル | サイズ | 入手先 | 保存先（`~/ComfyUI/models/`の中） | SHA-256の先頭 |
|---|---|---|---|---|
| `anima-turbo-v1.2.safetensors` | 4.18 GB | [モデルのページ](https://huggingface.co/circlestone-labs/Anima/tree/main/split_files/diffusion_models) | `diffusion_models` | `61399914175858db` |
| `qwen_3_06b_base.safetensors` | 1.19 GB | [モデルのページ](https://huggingface.co/circlestone-labs/Anima/tree/main/split_files/text_encoders) | `text_encoders` | `cd2a512003e2f9f3` |
| `qwen_image_vae.safetensors` | 0.25 GB | [モデルのページ](https://huggingface.co/circlestone-labs/Anima/tree/main/split_files/vae) | `vae` | `a70580f0213e6796` |

それぞれ`shasum -a 256`で確認し、ComfyUIを再起動してから`./kit check --model anima-turbo`を実行します。

## 4. MangaLoft

Mac版の[MangaLoft](https://mangaloft.org)を入れて開き、設定でAIエージェントの接続を許可します。

## 5. スクリプトの準備と確認

`cd `と入力し、このキットのフォルダーをドラッグしてReturnキーを押します。続けて次のコマンドを実行します。

    uv sync
    ./kit check

1行目で、スクリプトが使うパッケージを3つダウンロードします（約30 MB）。2行目を実行すると、準備できているものと足りないものが表示されます（表示は英語で、設定は何も変わりません）。最初の確認は、macOSが新しいパッケージを調べるため、数分かかることがあります。**Ready**と出たら、[チュートリアル](TUTORIAL.ja.md)に進んでください。

## 削除するには

`~/ComfyUI`を削除します。モデルもこの中にあります。uvが保存したパッケージは`uv cache clean`で消せます。`uv`自体は残しておいて構いません。

軽い描き直し（`draw.py --from`）を使うと、元の絵のコピーが`mangaloft-kit-…`という名前で`~/ComfyUI/input`に残ります。不要になったら削除してください。
