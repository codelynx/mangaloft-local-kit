# インストール

[English](INSTALL.md)

Appleシリコン（M1以降）を搭載したMacが対象です。空き容量は、ComfyUIに約2 GB、画像生成モデルに6〜22 GB必要です。モデルは手順3で選びます。30分ほどかかりますが、ほとんどはモデルのダウンロード待ちです。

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

*普通のアプリを使いたい場合：* [Comfy Desktop](https://docs.comfy.org/installation/desktop/macos)のほうが簡単にインストールできます。このキットでも、1ページを完成させて動作を確認しました。フォルダーの場所が違うので、手順3のAnimaの説明の最後も読んでください。アドレスが`http://127.0.0.1:8188`以外のときは、`draw.py`と`check.py`に`--server アドレス`を付けてください。

## 3. 画像生成モデル

使うモデルを先に選び、必要なものだけをインストールします。あとから追加もできます。

| 選択肢 | サイズ | 特徴 |
|---|---|---|
| **Anima Turboと追加機能** | 5.8 GB | 白黒の漫画にはこれをお勧めします。線が強く、服と髪型がコマごとに変わりにくくなります。追加機能は別の開発者のプログラムで、まだ試験的なものです。**非商用に限られます** |
| FLUX.2 kleinだけ | 16 GB | 顔と服が変わりにくく、絵はおとなしめです |
| Anima TurboとFLUX.2 klein | 22 GB | Animaで線の強い絵を描き、服の大きな間違いをkleinで直します。Animaを使うため、**非商用に限られます** |
| Anima Turboだけ | 5.6 GB | いちばん速く、サイズも小さめです。服はコマによって変わります。**非商用に限られます** |
| Animagine XL 4.0 | 6.9 GB | 光や雰囲気のある絵が得意です。顔と服はコマによって変わります |

どちらもメモリー64 GBのMacで確認しました。Animaは、追加機能も含めて32 GBのMacでも動きました。

### Anima Turbo：白黒のペン画が得意な、速いモデル

[Anima Turbo](https://huggingface.co/circlestone-labs/Anima)は、線の強い白黒の漫画を、Animagineの約半分の時間で描けます（[ガイド](models/anima-turbo/GUIDE.md)は英語）。**先にライセンスを確認してください。モデルを使えるのは非商用の目的に限られます。** 描いた絵は販売もできるとされています。ファイルは3つで、空き容量が5.6 GB必要です。

| ファイル | サイズ | 入手先 | 保存先（`~/ComfyUI/models/`の中） | SHA-256の先頭 |
|---|---|---|---|---|
| `anima-turbo-v1.2.safetensors` | 4.18 GB | [モデルのページ](https://huggingface.co/circlestone-labs/Anima/tree/main/split_files/diffusion_models) | `diffusion_models` | `61399914175858db` |
| `qwen_3_06b_base.safetensors` | 1.19 GB | [モデルのページ](https://huggingface.co/circlestone-labs/Anima/tree/main/split_files/text_encoders) | `text_encoders` | `cd2a512003e2f9f3` |
| `qwen_image_vae.safetensors` | 0.25 GB | [モデルのページ](https://huggingface.co/circlestone-labs/Anima/tree/main/split_files/vae) | `vae` | `a70580f0213e6796` |

それぞれ`shasum -a 256`で確認し、ComfyUIを再起動してから`./kit check --model anima-turbo`を実行します。

**追加機能（任意・試験的）：Animaにキャラクターの絵を見せる。** ComfyUIに[Ref Adapter v2](https://github.com/ArcAnima/ComfyUI-Anima-Ref-Adapter)を追加すると、コマごとに服が変わることが減ります。別の開発者による新しいプログラムで、お使いのMacの上で動きます。納得できる場合だけ追加してください。追加するファイルは0.18 GBで、Animaと同じく非商用に限られます。次のコマンドで、動作を確認した版が入ります（ComfyUI 0.34.0と0.31.1で確認）。

    cd ~/ComfyUI/custom_nodes && git clone https://github.com/ArcAnima/ComfyUI-Anima-Ref-Adapter && cd ComfyUI-Anima-Ref-Adapter && git checkout f02d54dd34593b4d4ce27b38de2a996049aeac58

次に、[配布ページ](https://huggingface.co/ElectronGirl/anima-ref-adapter/tree/main)から`anima_ref_adapter_v2_r64.safetensors`をダウンロードし、`~/ComfyUI/models/loras`に入れます（SHA-256の先頭は`71dda6079e18d354`）。ComfyUIを再起動して`./kit check --model anima-turbo`を実行すると、追加機能の状態も表示されます。

*Comfy Desktopの場合*は、フォルダーの場所が違います。試したMacでは、プログラムは`~/ComfyUI-Installs/（インストール名）/ComfyUI/custom_nodes`、ファイルは`~/ComfyUI-Shared/models/loras`でした。先にこの2つのフォルダーがあるか確認し、上の`~/ComfyUI`の代わりに使ってください。

### FLUX.2 klein：キャラクターを保てるモデル

[FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)は、キャラクターの絵を見て、同じ人物を別のポーズや場所で描けます（[ガイド](models/flux-2-klein-4b/GUIDE.md)は英語）。ファイルは3つで、空き容量が16 GB必要です。

| ファイル | サイズ | 入手先 | 保存先（`~/ComfyUI/models/`の中） | SHA-256の先頭 |
|---|---|---|---|---|
| `flux-2-klein-4b.safetensors` | 7.75 GB | [モデルのページ](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/tree/main) | `diffusion_models` | `ec3d4e733a771f61` |
| `qwen_3_4b.safetensors` | 8.04 GB | [Comfy-Org](https://huggingface.co/Comfy-Org/flux2-klein-4B/tree/main/split_files/text_encoders) | `text_encoders` | `6c671498573ac2f7` |
| `flux2-vae.safetensors` | 0.34 GB | [Comfy-Org](https://huggingface.co/Comfy-Org/flux2-klein-4B/tree/main/split_files/vae) | `vae` | `868fe7b343cc8f3a` |

それぞれ`shasum -a 256`で確認し、ComfyUIを再起動してから`./kit check --model flux-2-klein-4b`を実行します。

### Animagine XL 4.0

先に[モデルのページ](https://huggingface.co/cagliostrolab/animagine-xl-4.0)とライセンスを読んでください。ダウンロードするのは`animagine-xl-4.0-opt.safetensors`（6.94 GB）の1ファイルだけです。モデルのページの**Files**タブからでも、次のコマンドでもダウンロードできます。

    curl -L -C - -o ~/ComfyUI/models/checkpoints/animagine-xl-4.0-opt.safetensors.part \
      https://huggingface.co/cagliostrolab/animagine-xl-4.0/resolve/main/animagine-xl-4.0-opt.safetensors

保存先は`~/ComfyUI/models/checkpoints`です。15分以上かかるので、その間Macをスリープさせないでください。途中で止まったら、同じコマンドをもう一度実行すると続きから再開します。ファイルが壊れていないかは、次のコマンドで確認できます。

    shasum -a 256 ~/ComfyUI/models/checkpoints/animagine-xl-4.0-opt.safetensors.part

結果が`6327eca98bfb6538`で始まっていれば正常です。最後に、ファイル名の`.part`を外します。外すまでComfyUIには見えないので、途中のファイルを使ってしまうことはありません。

    cd ~/ComfyUI/models/checkpoints && mv -n animagine-xl-4.0-opt.safetensors.part animagine-xl-4.0-opt.safetensors

### 使うモデルを登録する

最初から決まっているモデルはありません。使うモデルを一度登録すると、次からはそのモデルで描きます。追加機能やkleinと組み合わせる場合も、Animaを登録します。

    ./kit use anima-turbo

ほかのモデルの名前は`flux-2-klein-4b`と`animagine-xl-4.0`です。`./kit use`だけを実行すると、登録したモデルを確認できます。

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
