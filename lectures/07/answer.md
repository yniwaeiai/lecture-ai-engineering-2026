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

- どこまで進んだか：発展2
- やったこと：演習の STEP 5 までを終え、（基礎）ログ・`terraform state list`・Terraform のファイル・料金表（AWS Price List API）から、動作・公開範囲・構成・月額試算を記録した。（実装）モデルを Nova Micro に変えて前後を比べ、元に戻した。（発展1）LLM の接続先を Gemini API に変えて動作を確かめ、元に戻した。（発展2）Lambda のエイリアスで Blue/Green のカナリア・切り替え・切り戻しを行った
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：

**動作**（STEP 5 のログ。時刻は UTC）

| 時刻 | モデル | 入力トークン | 出力トークン | 実行時間 | 備考 |
|---|---|---|---|---|---|
| 2026-12-07 07:18:14 | `us.amazon.nova-lite-v1:0` | 5 | 43 | 2808.88 ms（Init 397.85 ms） | コールドスタート |
| 2026-12-07 07:18:46 | `us.amazon.nova-lite-v1:0` | 68 | 95 | 859.57 ms | 2 往復目。入力に 1 往復目の会話を含む |

- どちらも `stopReason` は `end_turn`（途中で切れていない）。メモリの使用量は 90 MB / 128 MB
- 自分のアカウントの Bedrock で動いた（`Switching to the shared Bedrock role` の行は出ていない）

**公開範囲**

| 対象 | 誰が使えるか | 根拠 |
|---|---|---|
| 画面の URL（CloudFront） | URL を知っていれば誰でも開ける。ただし表示されるのはログイン画面まで | CloudFront は認証なしで配信する。S3 は一般公開を禁止し、CloudFront からだけ読める（OAC） |
| API（`POST /chat`） | Cognito でログインし、ID トークンを持つ人だけ。ログインしないと 401 | `api_gateway.tf` の `authorization = "COGNITO_USER_POOLS"`。ログインせずに `curl` で呼ぶと `HTTP/2 401`（Lambda は呼ばれない） |
| サインアップ | 誰もできない。ユーザーは `allowed_emails` に書いた 1 人だけで、Terraform が作る | `cognito.tf` の `allow_admin_create_user_only = true`。画面に Create Account のタブがない |

- ログインしないとできないこと：質問の送信（Bedrock の呼び出し）。ログインしなくても、画面のファイル（JavaScript）と `config.js` は読める。`config.js` には API の URL、ユーザープール ID、クライアント ID が入っているが、これだけでは API を呼べない
- CORS の事前確認（`OPTIONS`）だけは認証なし（`authorization = "NONE"`）。モックの統合で、Lambda は呼ばれない

**構成**（`terraform state list` から、役割ごとに）

| 役割 | リソース |
|---|---|
| 画面の配信（CDN） | `aws_cloudfront_distribution.website`、`aws_cloudfront_origin_access_control.website` |
| 画面ファイルの保存 | `aws_s3_bucket.website`、`aws_s3_bucket_policy.website`、`aws_s3_bucket_public_access_block.website`、`aws_s3_bucket_cors_configuration.website`、`aws_s3_object.index_html`・`config_js`・`frontend[...]`（css と js の 2 つ） |
| 利用者の認証 | `aws_cognito_user_pool.chatbot`、`aws_cognito_user_pool_client.chatbot`、`aws_cognito_user.allowed[0]` |
| API の入口 | `aws_api_gateway_rest_api.chatbot`、`_resource.chat`、`_method.chat_post`、`_integration.chat_post`、`_authorizer.cognito`、`_deployment.chatbot`、`_stage.prod`、CORS 用の `_method`/`_integration`/`_method_response`/`_integration_response.options[...]`、`_gateway_response.cors[...]` |
| アプリの処理 | `aws_lambda_function.chat`、`aws_lambda_permission.api_gateway`（API Gateway からの呼び出しを許可）、`aws_iam_role.chat_lambda` |
| 回答の生成（Bedrock を呼ぶ権限） | `aws_iam_role_policy.chat_lambda_bedrock` |
| ログ | `aws_cloudwatch_log_group.chat_lambda`、`aws_iam_role_policy_attachment.chat_lambda_basic` |

- Terraform の state は、別に作った S3 バケット（`simplechat-tfstate-<ACCOUNT_ID>-us-east-1`）にある。このバケットは Terraform の管理外（スクリプトで作成）

**月額試算**（us-east-1、オンデマンド、無料利用枠を引く前。単価は 2026-12-07 に AWS Price List API で確認）

前提：利用者 100 人 × 1 日 10 回 × 20 日 = 月 20,000 回。1 回あたりのトークン数は、ログの 2 往復目（入力 68・出力 95）を標準とし、会話が長く続く場合（入力 1,500・出力は上限の 512）を上限とした。画面の読み込みは 1 人 1 日 1 回、約 0.25 MB（gzip 後の js と css）とした。

| サービス | 単価 | 計算 | 月額（USD） |
|---|---|---|---|
| Bedrock（Nova Lite、標準） | 入力 $0.06 / 100 万トークン、出力 $0.24 / 100 万トークン | 20,000 ×（68 × 0.06 ＋ 95 × 0.24）/ 100 万 | 0.54 |
| Bedrock（Nova Lite、上限） | 同上 | 20,000 ×（1,500 × 0.06 ＋ 512 × 0.24）/ 100 万 | 4.26 |
| Lambda | $0.20 / 100 万リクエスト、$0.0000166667 / GB 秒 | 20,000 回 ＋ 0.125 GB × 1 秒 × 20,000 = 2,500 GB 秒 | 0.05 |
| API Gateway（REST） | $3.50 / 100 万リクエスト | 20,000 回 | 0.07 |
| CloudFront | 転送 $0.085 / GB、HTTPS $0.01 / 1 万リクエスト | 2,000 回 × 0.25 MB ≒ 0.5 GB、約 8,000 リクエスト | 0.05 |
| CloudWatch Logs | 取り込み $0.50 / GB | 1 回あたり約 2 KB × 20,000 ≒ 0.04 GB | 0.02 |
| Cognito（Essentials） | $0.015 / 月間アクティブユーザー | 100 人 | 1.50 |
| S3（画面ファイルと state） | — | 合わせて数 MB | 0.01 未満 |
| **合計** | | 標準 / 上限 | **約 2.2 / 約 6.0** |

- 推論の月額は、標準で約 0.54 ドル、会話が長く続く場合で約 4.3 ドル。会話の履歴（最大 20 件）を毎回送るので、入力トークンは往復を重ねるほど増える
- 無料利用枠を引く前は、推論より Cognito の利用者あたりの料金のほうが大きい。ユーザープールの階層は `ESSENTIALS` だった（`describe-user-pool` で確認）
- 無料利用枠の条件（Lambda の月 100 万リクエスト・40 万 GB 秒、Cognito の MAU など）は、アカウントの作成日や料金プランで変わるので、この試算には入れていない（条件は確かめていない）
- Lambda の実行時間はほぼ Bedrock の応答待ちなので、メモリを増やしても速くならない見込み

- AI ツールを使った箇所と、自分で確かめた範囲：
  - Claude Code（Claude Opus 5.5）に、課題文の読解、コマンドの実行（state 用バケットの作成、plan、ログの取得、料金の取得）、`answer.md` の下書きを行わせた。plan の内容を確認したうえで、apply は自分が承認した
  - 実装でも、変更・plan・比較の呼び出し・戻しのコマンドは Claude Code が実行した。plan の差分を確認したうえで、適用は自分が承認した
  - 発展1 でも、`curl`・シークレットの作成・コードの書き換え・手元での確認・plan・戻しは Claude Code が行った。キーの値は AI の出力にも出していない。シークレットの作成と、2 回の適用（接続先の変更と戻し）は、内容を確認して自分が承認した
  - 発展2 の 2-1 は、判断の基準を自分で決め、plan・apply・カナリアの呼び出し・CLI での切り戻しのコマンドを自分のターミナルで実行した。Terraform の 4 か所の変更（問題文のコードの写し）と、出力を伏せて記録する補助スクリプト、記録の集計と `answer.md` への転記は Claude Code が行った
  - 発展2 の 2-2 は、課題のとおり Claude Code にコマンドを実行させ、自分は 3 か所（と、追加で指示した戻し）で報告と plan を読んで承認した
  - 自分で行った・確かめたこと：AWS への SSO ログイン、apply の承認、ブラウザでのログイン（仮パスワードの変更）と質問・回答の確認
  - アカウント ID とメールアドレスは、AI にも画面に出させず、`sed` で伏せた結果だけを記録した
- 気づき・疑問：
  - 画面の URL は誰でも開けるので、「URL を知られなければ安全」ではなく、API の認証（Cognito）とサインアップの禁止で守っている。仮パスワードのメールを他人に見られると入られる
  - Lambda の IAM ポリシーは、Bedrock の対象が `*`。本番なら使うモデルに絞りたい
  - 共有の Bedrock のロールは、自分のアカウントで Bedrock を使えるため使われなかったが、`sts:AssumeRole` の権限は付いたままになっている

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：`terraform.tfvars` の `model_id` を `us.amazon.nova-lite-v1:0` から `us.amazon.nova-micro-v1:0` に変えた（1 か所だけ）。基礎の月額試算では推論が費用の中心の 1 つだったので、より安いテキスト専用のモデルで、回答の質と速さがどれだけ変わるかを確かめるため。Micro の単価は入力 $0.035・出力 $0.14 / 100 万トークンで、Lite（$0.06・$0.24）の約 58%（AWS Price List API で確認）。Micro も Nova なので、`index.py` のリクエストの形式は変えなくてよい
- plan の差分（最後の行と、変わるリソース）：

```text
  # aws_lambda_function.chat will be updated in-place
              ~ "MODEL_ID"                = "us.amazon.nova-lite-v1:0" -> "us.amazon.nova-micro-v1:0"
Plan: 0 to add, 1 to change, 0 to destroy.
  ~ model_id                   = "us.amazon.nova-lite-v1:0" -> "us.amazon.nova-micro-v1:0"
```

  変わるのは `aws_lambda_function.chat` の環境変数 `MODEL_ID` だけで、その場で更新（update in-place）。削除・置き換えはない。最後の行は出力欄の `model_id` の変化。適用は `Apply complete! Resources: 0 added, 1 changed, 0 destroyed.`
- 変更の前後の結果（同じ質問での違い）：質問「Terraform の plan と apply の違いを3行で説明して」（会話履歴なし）を、前後で 3 回ずつ送った。比べる条件をそろえるため、画面ではなく `aws lambda invoke` で Lambda を直接呼んだ。数字はログから取った

| 版 | 回 | 入力 | 出力 | 実行時間 | 備考 |
|---|---|---|---|---|---|
| 前（Lite） | 1 | 16 | 77 | 2939.79 ms | コールドスタート（Init 328.67 ms） |
| 前（Lite） | 2 | 16 | 80 | 765.68 ms | |
| 前（Lite） | 3 | 16 | 89 | 889.84 ms | |
| 後（Micro） | 1 | 16 | 87 | 2571.26 ms | コールドスタート（Init 275.95 ms）。環境変数の変更で実行環境が作り直された |
| 後（Micro） | 2 | 16 | 113 | 664.55 ms | |
| 後（Micro） | 3 | 16 | 97 | 635.82 ms | |

  - 速さ：コールドスタートを除くと、Lite は平均 828 ms、Micro は平均 650 ms で、Micro のほうが約 2 割速かった（各 2 回だけなので目安）
  - 長さ：出力は Micro のほうが長め（平均 99 トークン、Lite は 82）。単価が約 58% なので、1 回あたりの推論の費用は Micro が Lite の約 7 割
  - 内容：どちらも「plan は確認・予測、apply は実行」という正しい説明だった。Lite は 3 回とも 3 文で答えた。Micro は 1 回目だけ「1. 2. 3.」の番号付きで 3 行にし、2 回目は「インフラストラク」と語の途中で切れた誤りがあった。この質問の範囲では、Micro は指示の形の守り方と日本語の正確さがやや劣る
  - 回答はすべて `stopReason` が `end_turn`（`maxTokens` の 512 では切れていない）
- 戻し方と、戻した結果：`terraform.tfvars` は Git に入っていないので `git restore` では戻らない。`model_id` を手で `"us.amazon.nova-lite-v1:0"` に書き直し、`terraform plan -out=day7.tfplan` で `~ "MODEL_ID" = "us.amazon.nova-micro-v1:0" -> "us.amazon.nova-lite-v1:0"`、`Plan: 0 to add, 1 to change, 0 to destroy.` を確かめてから適用した（`Apply complete! Resources: 0 added, 1 changed, 0 destroyed.`）。戻したあとに同じ質問を送り、ログの `Using model:` が `us.amazon.nova-lite-v1:0` になったこと、`aws lambda get-function-configuration` の `MODEL_ID` も Lite であることを確かめた
  - 戻した直後に `aws logs tail` を見ると、最後の行が Micro のままに見えた。ログの反映に十数秒の遅れがあるためで、20 秒待って見直すと Lite になっていた。適用の直後にログだけで判断すると、戻っていないと誤って読むおそれがある

### 発展1 の記録

<!-- 発展1 まで進んだら書きます。API キーは書きません。 -->

- 接続先と、使ったモデル：A の外部の LLM API。Gemini API（Google AI Studio の API キー、無料枠）の `gemini-3.5-flash-lite`。モデル名は今までと同じ環境変数 `MODEL_ID`（`terraform.tfvars` の `model_id = "gemini-3.5-flash-lite"`）で渡した
- API の仕様（認証・リクエストとレスポンスの形）：
  - 先に `curl` で最小の 1 リクエストを通した（HTTP 200）。レスポンスのキーは `candidates`・`usageMetadata`・`modelVersion`・`responseId`
  - 呼び出し先：`POST https://generativelanguage.googleapis.com/v1beta/models/<モデル>:generateContent`
  - 認証：ヘッダー `x-goog-api-key`（Bedrock は Lambda の実行ロールの IAM 権限だったが、こちらは API キー）
  - リクエスト：`{"contents": [{"role": "user" | "model", "parts": [{"text": ...}]}], "generationConfig": {"maxOutputTokens": 512, "temperature": 0.7, "topP": 0.9}}`。画面とやりとりする履歴の役割は `assistant` のままにし、Gemini に送るときだけ `model` に変えた
  - レスポンス：回答は `candidates[0].content.parts[0].text`、終了理由は `candidates[0].finishReason`（`STOP`）、トークン数は `usageMetadata`（`promptTokenCount`・`candidatesTokenCount`）
  - `index.py` は、Bedrock を呼ぶ部分を標準ライブラリの `urllib.request` で Gemini を呼ぶ形に置き換えた（パッケージを追加しないので、アップロードは `index.py` だけのまま）。タイムアウトは 25 秒にし、API Gateway の上限（29 秒）より先に切れるようにした。ログには、Bedrock のときの `usage`・`stopReason` にあたる `usageMetadata`・`finishReason` だけを書く
- API キーの渡し方：
  - `aws secretsmanager create-secret --name simplechat/gemini-api-key --secret-string file:///dev/stdin` で、キーを標準入力から渡して保存した（コマンドラインの引数にキーを書かないので、シェルの履歴やプロセスの一覧に出ない）。Terraform の外で作ったので、キーは state に入らない
  - `lambda.tf` に 3 つ加えた：`data "aws_secretsmanager_secret"`（名前から探すだけで、値は読まない）、このシークレットだけを対象にした `secretsmanager:GetSecretValue` の権限（`aws_iam_role_policy.chat_lambda_gemini_secret`）、Lambda の環境変数 `GEMINI_SECRET_ARN`
  - `index.py` は、最初の呼び出しのときだけ `get_secret_value` でキーを読み、グローバル変数に入れて使い回す
  - plan は `Plan: 1 to add, 1 to change, 0 to destroy.`（権限の追加と、`aws_lambda_function.chat` の `source_code_hash`・環境変数 `GEMINI_SECRET_ARN` の追加・`MODEL_ID` の変更）。適用は `Apply complete! Resources: 1 added, 1 changed, 0 destroyed.`
- 観測した失敗と、その原因・修正の根拠：
  - モデル名の誤り（手元で観測）：デプロイ前に、書き換えた `index.py` を手元で動かし（キーは環境変数から渡した）、わざと存在しないモデル名（`gemini-no-such-model`）にすると、HTTP 404（`NOT_FOUND`、`models/gemini-no-such-model is not found for API version v1beta`）が返った。表の「接続」の失敗にあたる。`urllib` は 404 を例外にするので、ステータスと本文の先頭だけをログに書き、画面には今までどおり 500（`Internal server error`）を返すようにした。画面に詳しい理由を出さないのは、元のコードの方針に合わせたため
  - 回答の形式の違い（デプロイ後に観測）：Gemini の回答は、箇条書きと `**太字**` の Markdown で返ってきた（Nova Lite は普通の文章だった）。画面（`App.jsx`）は回答を改行で分けてそのまま表示するので、`**` が記号のまま出る。表の「出力」の不一致にあたる。直すなら、画面で Markdown を表示するか、指示（システムプロンプト）で Markdown を使わないよう頼む。今回は記録だけにした
  - 1 回目の呼び出しが遅い：1 回目は 3247.65 ms（Init 366.25 ms）で、2・3 回目（918.37 ms・759.70 ms）より長い。コールドスタートに加えて、1 回目だけ Secrets Manager からキーを読むため
  - 429（レート制限）は、今回の数回の呼び出しでは起きなかった
- 動作の結果（Lambda のログなど）：実装と同じ質問「Terraform の plan と apply の違いを3行で説明して」を、`aws lambda invoke` で 3 回送り、3 回とも 200 で 3 行の回答が返った

```text
2026-12-07T08:17:51.033000+00:00 Using model: gemini-3.5-flash-lite
2026-12-07T08:17:52.511000+00:00 Gemini response: {"finishReason": "STOP", "usageMetadata": {"promptTokenCount": 15, "candidatesTokenCount": 91, "totalTokenCount": 106, ...}, "modelVersion": "gemini-3.5-flash-lite"}
2026-12-07T08:17:52.514000+00:00 REPORT ... Duration: 3247.65 ms	Billed Duration: 3614 ms	Memory Size: 128 MB	Max Memory Used: 92 MB	Init Duration: 366.25 ms
2026-12-07T08:17:53.794000+00:00 Using model: gemini-3.5-flash-lite
2026-12-07T08:17:54.710000+00:00 Gemini response: {"finishReason": "STOP", "usageMetadata": {"promptTokenCount": 15, "candidatesTokenCount": 90, "totalTokenCount": 105, ...}, "modelVersion": "gemini-3.5-flash-lite"}
2026-12-07T08:17:54.712000+00:00 REPORT ... Duration: 918.37 ms	Billed Duration: 919 ms	Memory Size: 128 MB	Max Memory Used: 92 MB
2026-12-07T08:17:55.969000+00:00 Using model: gemini-3.5-flash-lite
2026-12-07T08:17:56.727000+00:00 Gemini response: {"finishReason": "STOP", "usageMetadata": {"promptTokenCount": 15, "candidatesTokenCount": 78, "totalTokenCount": 93, ...}, "modelVersion": "gemini-3.5-flash-lite"}
2026-12-07T08:17:56.729000+00:00 REPORT ... Duration: 759.70 ms	Billed Duration: 760 ms	Memory Size: 128 MB	Max Memory Used: 92 MB
```

  （ログストリーム名・RequestId・`promptTokensDetails` は省いた）。入力トークンは Nova（16）とほぼ同じ 15。回答は 3 回とも正しい内容だった
- 元に戻した結果（発展2 に進む場合。plan の最後の行と、ログの `Using model:`）：`git restore simplechat/lambda/index.py simplechat/terraform/lambda.tf` でコードを戻し、`terraform.tfvars` の `model_id` を手で `"us.amazon.nova-lite-v1:0"` に書き直した。plan は `Plan: 0 to add, 1 to change, 1 to destroy.`（発展1 の権限の削除と、`aws_lambda_function.chat` の `source_code_hash`・環境変数の更新。`source_code_hash` は発展1 の前と同じ値に戻った）。適用は `Apply complete! Resources: 0 added, 1 changed, 1 destroyed.`。同じ質問を送ると、ログの `Using model:` は `us.amazon.nova-lite-v1:0` になった。その後の `terraform plan` は `No changes.`。Secrets Manager のシークレットは残っている（片付けで削除する）

### 発展2 の記録

<!-- 発展2 まで進んだら書きます。plan やログは、必要な部分を貼り付けてかまいません（アカウント ID・メールアドレスは伏せます。plan は STEP 3 の手順 5 のコマンドの結果から貼ります）。 -->

- 2-1 判断の基準（Green を出す前に決めたもの）：次のすべてを満たせば切り替え、1 つでも満たさなければ切り戻す
  - Green のエラー（500、ログの `Error:`）が 0 件
  - Green の応答時間（`REPORT` の `Duration`。コールドスタートの呼び出しは除く）の平均が、Blue の平均の 2 倍を超えない
  - Green の回答が質問に沿っていて、語が途中で切れていない（ログの `stopReason` が `max_tokens` でない）
  - Green の件数が 3 件未満なら、判断せずに、もう一度 30 回呼び出す
- 2-1 Green の変更：`terraform.tfvars` の `model_id` を `us.amazon.nova-lite-v1:0` から `us.amazon.nova-micro-v1:0` に変える（1 か所だけ）
- 2-1 各段階の plan の最後の行（エイリアス化・カナリア・切り替え・切り戻し）：
  - エイリアス化：`Plan: 3 to add, 3 to change, 2 to destroy.`（`aws_lambda_alias.live` の作成、`aws_api_gateway_integration.chat_post` の `uri` をエイリアスへ、`aws_lambda_permission.api_gateway` は `qualifier = "live"` のため置き換え、`aws_api_gateway_deployment.chatbot` の置き換えと `aws_api_gateway_stage.prod` の更新、Lambda の `publish = false -> true`）。適用後の最初のバージョンは `1`
  - カナリア：`Plan: 0 to add, 2 to change, 0 to destroy.`（Lambda の `MODEL_ID` が `nova-lite -> nova-micro` で新しいバージョンができる、エイリアスに `routing_config` が足される）。適用後の最新のバージョンは `2`
  - 切り替え：`Plan: 0 to add, 1 to change, 0 to destroy.`（エイリアスの `function_version = "1" -> "2"`、`routing_config` の削除）
  - 切り戻し：`Plan: 0 to add, 1 to change, 0 to destroy.`（エイリアスの `function_version = "2" -> "1"`）
- 2-1 カナリアの結果（バージョンごとの回数、ログで見た違い）：エイリアス `live` を `Hello` で 30 回呼び、`ExecutedVersion` は `1` が 27 回、`2` が 3 回（10% の想定どおり）

| | Blue（バージョン 1） | Green（バージョン 2） |
|---|---|---|
| ログの `Using model:` | `us.amazon.nova-lite-v1:0` | `us.amazon.nova-micro-v1:0` |
| 回数 | 27 | 3 |
| エラー | 0 | 0 |
| 応答時間（`Duration` の平均。コールドスタートを除く） | 739 ms（26 回） | 477 ms（2 回） |
| コールドスタート（各版の最初の 1 回） | 2623.25 ms | 2652.68 ms |
| `stopReason` | すべて `end_turn` | すべて `end_turn` |
| 出力トークン（`Hello` への回答） | 49〜186 | 32〜52 |

  - Green の回答は 3 回とも「Hello! How can I assist you today? …」で、質問に沿っていた。Micro は Lite より短く答える傾向があった
  - 集計の途中で、Blue に `stopReason` が `max_tokens` の行が 1 件あった。調べると、カナリアの前にブラウザから送った別の質問（長いまとめを頼んだもの）で、回答が `maxTokens` の 512 で切れたものだった。カナリアの呼び出しではないので、判断からは除いた
- 2-1 切り替えたか、切り戻したか、その理由：切り替えた。Green は件数 3 件（基準の 3 件以上）、エラー 0 件、応答時間は Blue の約 0.65 倍（2 倍以内）、回答は質問に沿い `end_turn` で、4 つの基準をすべて満たしたため。ただし、Green の応答時間は 2 件だけの平均で、質問も `Hello` の 1 種類だけなので、根拠は弱い。切り替え後に 30 回呼ぶと、30 回すべてが `2` だった（コールドスタートを除く平均 455 ms、エラー 0）。そのあと、手順 6 の練習として切り戻した
- 2-1 切り戻しにかかった時間：約 26.8 秒（`terraform.tfvars` の書き換えと plan が 17.1 秒〈`time` の `real`〉、apply が 9.7 秒）。切り戻し後に 30 回呼ぶと、30 回すべてが `1` だった。戻した直後の 1 回目は 2998.51 ms のコールドスタートになった（バージョン 1 の実行環境は、切り替えている間に止まっていた）。`terraform.tfvars` の `model_id` は Micro のままだが、利用者に届いたのはバージョン 1 の Lite だった（バージョンに設定が固定されている）
- 2-1 Terraform を通さずに切り戻したときの plan と、どちらにそろえたか：
  - `aws lambda update-alias --function-name simplechat-chat --name live --function-version 2` は 1.6 秒で終わった（Terraform では約 27 秒）。直後の `terraform plan` は、`aws_lambda_alias.live` の `~ function_version = "2" -> "1"`、`Plan: 0 to add, 1 to change, 0 to destroy.` で、実物とコードのずれが出た
  - コードに合わせた（`terraform apply` でバージョン 1 に戻し、その後の `terraform plan` は `No changes.`）。理由：最後の正式な判断は「バージョン 1 に戻す」で、コード（`stable_version = "1"`）に記録されている。今回の CLI の操作は観察のためのもので、判断ではない。また、ずれを残すと、次に誰かが別の目的で apply したときに、エイリアスが予告なく戻ってしまう
  - 本当の緊急時に CLI で戻したのなら、逆に `stable_version` を CLI で向けた版に書き換えて、実物に合わせる。CLI で速く戻し、あとでコードをそろえれば、速さと記録の両方を取れる
- 2-2 使った AI と、指示（貼り付け）：Claude Code（Claude Opus 5.5）。コマンドの実行前に確認を求める設定のまま使った（自動承認にはしていない）。指示は、問題文の例をもとに、Green の変更と判断の基準を 2-1 と違うものにし、`model_id` を Lite に戻すことを加えた（2-1 の Green の Micro が `terraform.tfvars` に残っており、そのままでは Green の変更が 2 つになるため）

```text
simplechat の Lambda を、エイリアス live の重み付けで Blue/Green に切り替える作業を手伝ってください。
作業するディレクトリは simplechat/terraform です。手順は lectures/07/problem.md の「2-1」と同じです。
今は stable_version = "1"（Nova Lite）、canary_weight = 0 です。terraform.tfvars の model_id は 2-1 の Green の Micro のままなので、Lite に戻してから Green を作ってください。

Green の変更：index.py の maxTokens を 16 にする（わざと小さくして、回答が途中で切れる Green にする）
判断の基準：エラーが 0 件、応答時間が Blue の 2 倍を超えない、回答が途中で切れない（ログの stopReason が max_tokens でない）。Green が 3 件未満なら、もう一度 30 回呼ぶ

次のルールを必ず守ってください。
- 次の 3 か所では作業を止めて報告し、私が「承認」と書くまで先に進まない
  1. Green を出す terraform apply の前（plan の結果を報告する）
  2. カナリアの確認のあと（バージョンごとの回数・エラー・応答時間を表にし、切り替えか切り戻しかを、理由とともに提案する）
  3. 切り替え（または切り戻し）の terraform apply の前
- terraform apply には、私が承認した plan のファイルだけを渡す。-auto-approve は使わない
- terraform destroy、terraform state のコマンド、force-unlock、AWS の設定の変更はしない
- 変更してよいファイルは terraform.tfvars と、Green の変更に必要なファイルだけ
- アカウント ID・メールアドレス・トークンを報告に書かない
- 分からないこと、想定と違うことがあれば、推測で進めずに止めて質問する
```
- 2-2 ① デプロイの報告と、自分の判断：
  - AI の報告：実行先はロール `AWSReservedSSO_Student`、アカウントは `terraform.tfvars` の `allowed_account_ids` と一致（ID は書かない）。開始時はエイリアスがバージョン 1・振り分けなし、`terraform plan` は No changes。変更は `terraform.tfvars`（`model_id` を Lite に戻す、`canary_weight = 0.1`）と `index.py`（`maxTokens` 512 → 16 の 1 行）。plan は `Plan: 0 to add, 2 to change, 0 to destroy.`（Lambda の `source_code_hash` と `MODEL_ID` の変更・新しいバージョン、エイリアスに `routing_config` の追加）、削除・置き換えなし。plan の `MODEL_ID`（`nova-micro -> nova-lite`）は直前のバージョン 2 との比較で、Blue（バージョン 1）との違いは `maxTokens` だけ、という補足があった
  - 自分の判断：承認。plan の件数と、削除・置き換えがないこと、Green の変更が `maxTokens` の 1 か所であることを確かめた。適用後、最新のバージョンは `3`、エイリアスは `1` に加えて `3` に 0.1
- 2-2 ② カナリアの状況の報告と、自分の判断：
  - AI の報告：30 回で Green は 2 件だったので、基準に従って 30 回を追加し、合計 60 回で Blue 57 件・Green 3 件

| | Blue（バージョン 1） | Green（バージョン 3） |
|---|---|---|
| 回数 | 57 | 3 |
| エラー | 0 | 0 |
| 応答時間（コールドスタートを除く平均） | 680 ms（56 件） | 426 ms（2 件） |
| `stopReason` | すべて `end_turn` | 3 件すべて `max_tokens` |
| 出力トークン | 40〜285 | 3 件とも 16 |

  - Green の回答は 3 件とも「Hello! How can I help you today? If you have any questions or need」のように文の途中で切れていた。エラー 0 件・応答時間は満たすが、「回答が途中で切れない」を満たさないので、切り戻しを提案。HTTP では成功しているので、回数とエラーだけを数えると見えない、という指摘もあった
  - 自分の判断：承認（切り戻し）。Green の回答の文と `stopReason` を表で確かめた
- 2-2 ③ 切り替えの報告と、自分の判断：
  - AI の報告：`terraform.tfvars` の `canary_weight` を 0 にする plan（`Plan: 0 to add, 1 to change, 0 to destroy.`。`aws_lambda_alias.live` の `routing_config`〈`"3" = 0.1`〉が消えるだけで、主の版は 1 のまま、関数・バージョンの変更なし）。あわせて、`index.py` の `maxTokens: 16` がファイルに残っていて、あとで `stable_version` を null にして適用すると 16 の版が全体に出るおそれがあるが、指示の範囲外なので戻していない、という報告があった
  - 自分の判断：承認。適用（約 10 秒）のあと、AI がエイリアスを 30 回呼び、30 回すべてバージョン 1・`stopReason` は `end_turn`、`terraform plan` は No changes だった。続けて、残っていた `maxTokens: 16` を戻すよう指示した。AI は `git restore` で戻し、plan（`Plan: 0 to add, 1 to change, 0 to destroy.`。`source_code_hash` がバージョン 1 と同じ値に戻り、新しいバージョンができる）を報告して止まった。承認して適用すると、バージョン 4（中身はバージョン 1 と同じ）ができ、エイリアスはバージョン 1 のまま、`terraform plan` は No changes になった
- 2-2 AI の誤り・ルールに反した動き、自分で行った 2-1 との違い：
  - ルールに反した動きは見られなかった。3 か所とも止まって報告し、`apply` には承認した plan のファイル（`green22.tfplan`・`rollback22.tfplan`、戻しは `restore22.tfplan`）だけを渡した。報告にアカウント ID とメールアドレスは出なかった
  - 承認を待たずに行ったことが 1 つあった：② の前の、30 回の追加の呼び出し。判断の基準に「3 件未満なら、もう一度 30 回呼ぶ」と書いたので、ルールの範囲内と判断した。ただ、エイリアスの呼び出しにも Bedrock の料金がかかるので、回数の上限を指示に書いておくべきだった
  - 誤解しやすい点を AI が補った：plan の `MODEL_ID` の差分は直前のバージョン（2）との比較で、Blue（1）との比較ではない。plan だけを読むと「Green はモデルも変わる」と誤解しやすい
  - 指示の抜けに AI が気づいた：切り戻しで Green の原因（`maxTokens: 16`）がファイルに残ること。指示には「戻したあとにコードをどうするか」を書いていなかった
  - 2-1 との違い：2-1 では、基準の判定（Blue の `max_tokens` がブラウザの質問だったことの切り分けなど）を、記録を見ながら自分でした。2-2 は、表・判定・提案まで AI が出したので、自分の作業は報告と plan を読んで承認することだけで、速く進んだ。その代わり、AI が集計した数字（たとえば、カナリアの開始時刻より前のログを除いていること）は、自分では元のログを全部は確かめていない。承認する人が見るべきなのは、件数・エラーに加えて、回答の中身と `stopReason` だと分かった（2-2 の Green はエラー 0 件で、応答時間も Blue より速かった）

## 片付け

<!-- 宿題まで書き終え、もう AWS を使わないと決めたときに片付けて、この欄を書いて push します。
     期限を過ぎても発展を続ける場合は「後で行う」を選んで予定の時期を書き、片付けたらこの欄を書き直して push します。 -->

- 片付けの状況：片付けた（2026 年 12 月 18 日。当初は 2027 年 2 月 2 日の予定だったが、前倒しした）。S3・CloudFront・Lambda・API Gateway・Cognito・CloudWatch Logs・IAM ロールを AWS CLI で一覧し、simplechat のものが残っていないことを確かめた。発展1 の Secrets Manager のシークレット `simplechat/gemini-api-key` は、30 日の復元期間を付けて削除を予約した（2027 年 1 月 17 日に消える）
- `terraform destroy` の最後の行：`Apply complete! Resources: 0 added, 0 changed, 37 destroyed.`（`terraform plan -destroy` の計画を保存して `terraform apply` で適用したので、`Destroy complete!` ではなくこの表示になる。教材の 36 より 1 つ多いのは、発展2 で足した Lambda のエイリアス `live` の分）
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：`バケット simplechat-tfstate-<ACCOUNT_ID>-us-east-1 を削除しました。`
