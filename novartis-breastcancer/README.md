# Novartis｜分析環境の準備

[大会概要](https://www.kaggle.com/competitions/novartis-breastcancer) ・ [データ仕様](https://www.kaggle.com/competitions/novartis-breastcancer/data) ・ [参加規約](https://www.kaggle.com/competitions/novartis-breastcancer/rules)

Python 3.12 と uv を使い、VS Code で生存時間分析を始めるための環境です。公開範囲を環境設定と準備手順に限定しています。実データと解法は含みません。

## Windows での初回セットアップ

Git、[uv](https://docs.astral.sh/uv/getting-started/installation/)、VS Code を用意します。初めて取得するときは PowerShell で以下を実行します。

```powershell
git clone https://github.com/hayahidehasegawa/kaggle.git
Set-Location kaggle
```

すでに取得済みなら、既存の kaggle フォルダで `git pull --ff-only` を実行します。次はどちらの場合もリポジトリ直下から始めます。

```powershell
Set-Location novartis-breastcancer
uv run --locked prepare.py
code .
```

初回は Python 3.12 と依存ライブラリを必要に応じて取得します。既存の仮想環境の有効化は不要です。コマンドで VS Code が開かない場合はメニューからこのフォルダを開きます。

1. 推奨拡張機能の Python と Jupyter を有効にします。
2. `work/00_environment.ipynb` を開き、右上のカーネル選択からこのプロジェクトの `.venv` を選びます。Windows での実体は `.venv/Scripts/python.exe` です。
3. セルを実行し、`Workspace OK` が表示されれば完了です。準備コマンドを再実行しても作成済みのノートや記録は上書きしません。

## ローカルでの作業場所

| 場所 | 用途 |
|---|---|
| `work/data/raw/` | 参加規約に同意した本人が取得した原本。展開時のディレクトリ構成を保持 |
| `work/data/processed/` | 前処理の結果 |
| `work/` | 非公開の分析ノート、仮説メモ strategy.md、実験台帳 experiments.csv |
| `work/src/`、`work/configs/` | 分析コード、実験ごとの設定 |
| `work/outputs/`、`work/submissions/` | 検証予測、学習結果、提出候補 |

ローカル環境には pandas、NumPy、SciPy、scikit-learn、lifelines、Matplotlib、seaborn、ipykernel が入ります。依存関係は `uv.lock` に固定しています。確認には `uv lock --check` と `uv pip check` を使えます。

## データと提出の扱い

- このリポジトリは公開です。除外設定はこのフォルダの内側だけに適用されます。親フォルダにはデータを置かず、強制追加を避けてください。除外設定はアクセス制限やバックアップを兼ねません。
- 認証ファイルはリポジトリ外に保存します。患者ごとの記録、予測、出力付きのノートを外部AIや公開リポジトリに送らないでください。
- 提出用コードは非公開の Kaggle Notebook で大会データを追加し、インターネットをオフにして検証します。ローカルと Kaggle のパッケージ構成は異なる場合があります。準備コマンドは参加登録、データ取得、提出を行いません。
