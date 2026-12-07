# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：`Plan: 36 to add, 0 to change, 0 to destroy.`
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text
  # aws_lambda_function.chat will be created
  + resource "aws_lambda_function" "chat" {
      + architectures                  = (known after apply)
      + arn                            = (known after apply)
      + code_sha256                    = (known after apply)
      + filename                       = "./.build/chat_lambda.zip"
      + function_name                  = "simplechat-chat"
      + handler                        = "index.lambda_handler"
      + id                             = (known after apply)
      + invoke_arn                     = (known after apply)
      + last_modified                  = (known after apply)
      + memory_size                    = 128
      + package_type                   = "Zip"
      + publish                        = false
      + qualified_arn                  = (known after apply)
      + qualified_invoke_arn           = (known after apply)
      + region                         = "us-east-1"
      + reserved_concurrent_executions = -1
      + response_streaming_invoke_arn  = (known after apply)
      + role                           = (known after apply)
      + runtime                        = "python3.14"
      + signing_job_arn                = (known after apply)
      + signing_profile_version_arn    = (known after apply)
      + skip_destroy                   = false
      + source_code_hash               = "yr8KS91rKOG5qhpSU52R/WVXcLel5qjRTdAml51NOro="
      + source_code_size               = (known after apply)
      + tags_all                       = {
          + "Environment" = "Dev"
          + "ManagedBy"   = "Terraform"
          + "Project"     = "simplechat"
        }
      + timeout                        = 30
      + version                        = (known after apply)

      + environment {
          + variables = {
              + "MODEL_ID"                = "us.amazon.nova-lite-v1:0"
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::<ACCOUNT_ID>:role/simplechat-shared-bedrock"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }
```

- STEP 4 の apply の最後の行：`Apply complete! Resources: 36 added, 0 changed, 0 destroyed.`
- STEP 4 の `cloudfront_distribution_id`：`E3ADN1ZJ3JMPE3`
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：`HTTP/2 401`
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-07T07:18:14.678000+00:00 2026/12/07/[$LATEST]514aa04774244d008ff8d86f236cb103 Using model: us.amazon.nova-lite-v1:0
2026-12-07T07:18:15.592000+00:00 2026/12/07/[$LATEST]514aa04774244d008ff8d86f236cb103 Bedrock response: {"output": {"message": {"content": [{"text": "私はオープンアシスタントという人工知能です。特定の名前は持っていませんが、オープンアシスタントと名乗っています。あなたは何かお手伝いできますか？"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 5, "outputTokens": 43, "totalTokens": 48, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-07T07:18:15.599000+00:00 2026/12/07/[$LATEST]514aa04774244d008ff8d86f236cb103 REPORT RequestId: 9f7e0eaf-a233-44a7-841d-46f4871b1891	Duration: 2808.88 ms	Billed Duration: 3207 ms	Memory Size: 128 MB	Max Memory Used: 90 MB	Init Duration: 397.85 ms
2026-12-07T07:18:46.099000+00:00 2026/12/07/[$LATEST]514aa04774244d008ff8d86f236cb103 Using model: us.amazon.nova-lite-v1:0
2026-12-07T07:18:46.944000+00:00 2026/12/07/[$LATEST]514aa04774244d008ff8d86f236cb103 Bedrock response: {"output": {"message": {"content": [{"text": "Neurips2026は、2026年12月14日から19日にかけて開催予定の国際会議です。\n詳細なスケジュールについては、Neurips2026の公式ウェブサイトを確認してください。\n\nNeurips2026のウェブサイトはこちらです\nhttps://neurips.cc/Conferences/2026/Main/CallForPapers\n\nご希望の情報は見つかりましたか？"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 68, "outputTokens": 95, "totalTokens": 163, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-07T07:18:46.958000+00:00 2026/12/07/[$LATEST]514aa04774244d008ff8d86f236cb103 REPORT RequestId: 912bb9b9-7ee4-4bd2-9d82-e899f1352af9	Duration: 859.57 ms	Billed Duration: 860 ms	Memory Size: 128 MB	Max Memory Used: 90 MB
```

- 気づき・疑問：
  - plan は作成（add）だけで、削除・置き換えはなかった。Lambda に許可される Bedrock の操作は `bedrock:InvokeModel` と `bedrock:InvokeModelWithResponseStream` だが、対象（Resource）は `*` で、モデルを限定していない。宿題でモデルを替えられるようにするためと思われるが、本番では使うモデルの ARN に絞るほうが安全だと考えた
  - 自分のアカウントの Bedrock（Nova Lite）がそのまま使えたため、ログに `Switching to the shared Bedrock role` は出ず、共有の Bedrock には切り替わらなかった
  - 1 回目の呼び出しは `Init Duration: 397.85 ms` が付き、`Duration` も 2808.88 ms と長かった（コールドスタート）。2 回目は 859.57 ms だった
  - 2 回目の質問の入力トークン数（68）は 1 回目（5）より多い。それまでの会話の履歴も入力に含めて送っているためで、会話が長くなるほど 1 回あたりの費用が増える
  - 回答の内容は検証されない。2 回目の回答には日程と URL が含まれていたが、モデルが外部を検索しているわけではないので、正しいとは限らない（この回答の正否は確かめていない）
  - 作業は Codespaces ではなく手元の Linux で、devcontainer と同じ版の Terraform（1.17.2）を使って行った

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎 / 実装 / 発展1 / 発展2
- やったこと：
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
- AI ツールを使った箇所と、自分で確かめた範囲：
- 気づき・疑問：

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：
- plan の差分（最後の行と、変わるリソース）：
- 変更の前後の結果（同じ質問での違い）：
- 戻し方と、戻した結果：

### 発展1 の記録

<!-- 発展1 まで進んだら書きます。API キーは書きません。 -->

- 接続先と、使ったモデル：
- API の仕様（認証・リクエストとレスポンスの形）：
- API キーの渡し方：
- 観測した失敗と、その原因・修正の根拠：
- 動作の結果（Lambda のログなど）：
- 元に戻した結果（発展2 に進む場合。plan の最後の行と、ログの `Using model:`）：

### 発展2 の記録

<!-- 発展2 まで進んだら書きます。plan やログは、必要な部分を貼り付けてかまいません（アカウント ID・メールアドレスは伏せます。plan は STEP 3 の手順 5 のコマンドの結果から貼ります）。 -->

- 2-1 判断の基準（Green を出す前に決めたもの）：
- 2-1 Green の変更：
- 2-1 各段階の plan の最後の行（エイリアス化・カナリア・切り替え・切り戻し）：
- 2-1 カナリアの結果（バージョンごとの回数、ログで見た違い）：
- 2-1 切り替えたか、切り戻したか、その理由：
- 2-1 切り戻しにかかった時間：
- 2-1 Terraform を通さずに切り戻したときの plan と、どちらにそろえたか：
- 2-2 使った AI と、指示（貼り付け）：
- 2-2 ① デプロイの報告と、自分の判断：
- 2-2 ② カナリアの状況の報告と、自分の判断：
- 2-2 ③ 切り替えの報告と、自分の判断：
- 2-2 AI の誤り・ルールに反した動き、自分で行った 2-1 との違い：

## 片付け

<!-- 宿題まで書き終え、もう AWS を使わないと決めたときに片付けて、この欄を書いて push します。
     期限を過ぎても発展を続ける場合は「後で行う」を選んで予定の時期を書き、片付けたらこの欄を書き直して push します。 -->

- 片付けの状況：済 / 後で行う（予定の時期：　　）
- `terraform destroy` の最後の行：
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：
