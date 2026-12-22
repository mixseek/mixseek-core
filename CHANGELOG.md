# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [PEP 440](https://peps.python.org/pep-0440/).

## v0.1.0a24 (2026-12-22)

### Feat

- **config**: 無視される旧サービスティア設定を警告する
- **deps**: Pydantic AI 2.x に移行する
- **auth**: Google モデルの新プレフィックス google: / google-cloud: を受け付ける

### Fix

- **config**: Claude 5.5 で無視される temperature 指定を取り除く
- **agents**: メンバーエージェントの入力・出力トークン数が集計されない問題を修正

### Refactor

- **config**: モデル ID を新プレフィックスと Claude 5.5 系に更新する

### 互換性に関する注意

- Pydantic AI 2.x が必須になった。カスタムエージェントで Pydantic AI の API を直接使っている場合は 2.x 向けの書き換えが必要
- モデルのプレフィックスは `google:` / `google-cloud:` が正式名称。旧名称の `google-gla:` / `google-vertex:` も引き続き使える
- 既定モデルの表記は `google:gemini-flash-lite-latest`。同梱エージェントは code-exec が Claude Haiku 5.5、web-fetch が Claude Sonnet 5.5 を使う
- `google_model_settings` の `google_vertex_service_tier` / `google_service_tier` は無視され、警告が出る。
  Vertex AI は `google_cloud_service_tier`、Gemini API は `service_tier` に書き換える
- エージェント実行スパンのトークン数の属性が `gen_ai.aggregated_usage.*` に変わった
- Claude 5.5 系は `temperature` を受け付けない（指定は無視され、警告が出る）
- Grok（`grok:` / `grok-responses:`）は接続方式を変更しており、実環境では未検証

## v0.1.0a23 (2026-11-12)

### Feat

- **observability**: JsonSpanProcessor を MIXSEEK_JSON_SPAN_LOG で無効化可能にする

### Fix

- **observability**: LOGFIRE_PRIVACY_MODE の不正値で CLI を停止させない
- **observability**: MIXSEEK_JSON_SPAN_LOG の不正値で CLI を停止させない

## v0.1.0a22 (2026-10-26)

### Fix

- **auth**: stop passing deprecated vertexai=False to GoogleProvider
- **auth**: disable server-side tool invocations for Vertex AI Gemini models

## v0.1.0a21 (2026-10-23)

### Fix

- **ci**: restrict GITHUB_TOKEN to contents: read in CI workflows
- **deps**: cap pydantic-ai-slim below 2 until GrokProvider is replaced
- **deps**: fix CLI startup on typer 0.26+ and undeclared direct deps

## v0.1.0a20 (2026-10-21)

### Fix

- **docker**: ベースイメージを trixie に移行し uv 0.13.4 を取得可能にする
- **docker**: uv を 0.13.4 に更新し eMudhra/emSign CA インシデントに対応

## v0.1.0a19 (2026-09-15)

### Fix

- **prompt_builder**: score_details と独自テンプレートのタグを中和対象に加える
- **prompt_builder**: プロンプトインジェクションに対する境界の防御を追加

### Refactor

- **prompt_builder**: injection モジュールを utils へ移しモジュール先頭で import する

## v0.1.0a18 (2026-09-15)

### Feat

- **devcontainer**: VS Code Dev Container 設定を追加

### Fix

- **devcontainer**: venv をホーム配下へ移し .python-version をビルド時に固定
- レビュー指摘対応（ドキュメントの具体バージョン削除・評価テストのモデル名統一）
- Gemini Code Assist レビュー対応（重複モデル名の解消・テスト検証力の回復）

### Refactor

- **prompt_builder**: Frontmatter と XML タグでプロンプトの境界を明確化

## v0.1.0a17 (2026-07-09)

### Perf

- restore google-cloud-aiplatform (Vertex 実行に必要)
- slim runtime deps (pydantic-ai-slim, streamlit を optional 化)

## v0.1.0a16 (2026-05-15)

### Feat

- **model-settings**: pydantic-ai ModelSettings/GoogleModelSettings の TOML 設定を追加
- **workflow**: workflow mode の E2E サンプル一式を追加
- **workflow**: function plugin に path ロード方式を追加
- **preflight**: workflow mode 設定の検証に対応
- **workflow**: add ExecutionStrategy/LeaderStrategy/WorkflowStrategy
- **config**: add load_workflow_settings and load_unit_settings
- **config**: add WorkflowTomlSource for workflow TOML loading
- **workflow**: add workflow execution package
- **config**: workflow-mode 用 Pydantic スキーマを追加

### Fix

- **config/sources**: model_settings/google_model_settings が TOML 変換で落ちていた問題を修正
- **tests**: TypedDict 厳密チェック対応で google_thinking_config 参照を cast 経由に
- **docs**: admonition のレンダリング崩れを修正
- **round_controller**: develop マージ後の team_config 参照を修正
- **workflow-sample**: format_as_markdown 出力から user_prompt を削除
- **workflow-sample**: exampleのパラメータ変更
- **workflow-sample**: previous_steps の or {} フォールバックを削除

### Refactor

- **core/model_settings**: type:ignore を typing.cast に置き換え
- **utils/toml**: ファイルパス検証を is_file() に変更
- **workflow**: function plugin の path 検証を is_file() で厳密化
- **preflight**: _validate_teams の内部不整合検出メッセージを明確化
- **preflight**: unit_kind.py を util.py にリネームし共通 TOML ヘルパーを再利用
- **preflight**: _validate_auth の workflow_settings_list を必須引数化
- **preflight**: unit_kinds 引数を廃止し各 validator が個別判定
- **round_controller**: 未使用の self.team_config 属性を削除
- **orchestrator**: load_unit_settings の重複呼び出しを解消
- **orchestrator**: switch load_team_config to load_unit_settings
- **round_controller**: delegate team mode to Strategy and switch to load_unit_settings
- **workflow**: tighten _logfire_span return type
- **workflow**: expose WorkflowContext step builder methods
- **workflow**: remove PR/design-doc references from comments
- **test**: split workflow test files into focused modules
- **config**: extract TOML path resolution into load_toml_with_workspace
- **config**: workflow スキーマの重複検出を Counter で O(N) 化
- **config**: _resolve_bundled_system_instruction ヘルパーを抽出

## v0.1.0a15 (2026-04-24)

### Feat

- **judgment**: add judge_on_final_round configuration for API cost management
- **judgment**: add judge_on_final_round option to control LLM calls in final round

### Fix

- **test**: CodeQL誤検知を回避するためテスト文字列を変更

## v0.1.0a14 (2026-04-15)

### Fix

- **cli**: exec.pyのステップ番号重複を修正（3重複→4〜10に連番化）
- **logging**: UI側のtype: ignore[arg-type]をcast(LogFormatType/LevelName)に統一
- **logging**: logging_setup.pyのLogfireハンドラエラーログを構造化
- **logging**: evaluator.pyのカスタムメトリクスロードエラーログを構造化
- CLAUDE.mdのリバートとlog-refactor.md計画ファイルの削除
- **logging**: JsonSpanProcessorにtrace_idとeventsを追加
- **config**: config/logging.pyのPR範囲外docstring翻訳を元に戻す
- **config**: constants.pyのPR範囲外コメント翻訳を元に戻す
- **typing**: logfire.pyのAny型をTYPE_CHECKINGガードで具体型に変更
- **logging**: JSONログ出力時の二重エスケープ・Unicodeエスケープを修正
- **typing**: CI mypyエラー34件を修正
- **ui**: ループ内の冗長なimport jsonを削除
- **logging**: extra dictの冗長なtimestampフィールドを削除
- **logging**: copilotレビュー指摘を修正（実装3件+テスト3件）
- **logging**: copilotレビュー指摘2点を修正

### Refactor

- **cli**: setup_logfire_from_cliのmodel_copy 2行を1行に統合
- **examples**: adk_researchのロガーNOTEコメントを1行に短縮
- **cli**: logfire/logging初期化ロジックをCLI共通ヘルパーに統一
- **logging**: _STANDARD_FIELDSをモジュールレベル定数に統一
- **cli**: --log-format オプション追加、setup_logfire シグネチャ対応
- **logging**: root logger → "mixseek" named loggerに統一し4モード対応

## v0.1.0a13 (2026-04-08)

### Feat

- **cli**: add --dry-run flag to exec command with preflight integration
- **config**: add preflight check module for dry-run validation

### Fix

- **test**: update exec tests to use preflight_result.orchestrator_settings
- **config**: change empty teams preflight status from WARN to ERROR
- **evaluator**: use acronym-aware regex for CamelCase to snake_case conversion
- **config**: use LeaderAgentSettings default instead of hardcoded model ID

### Refactor

- **config**: remove | Any union from validator signatures for type safety
- **config**: reuse preflight-loaded settings to eliminate double config load
- **config**: remove unused CheckStatus.WARN and warn_count
- **config**: split preflight.py into package with validators/ subdirectory

## v0.1.0a12 (2026-04-02)

### Fix

- apply ruff format to orchestrator.py
- **cli**: display partial success teams in leaderboard and summary
- **orchestrator**: recover partial results when team fails mid-round
- **cli**: return proper exit codes from exec command based on team results

### Refactor

- **orchestrator**: remove unreachable except PartialTeamFailureError
- extract partial_team_ids property and recovery helper to reduce duplication
- **cli**: simplify exit code logic by removing intermediate variable

## v0.1.0a11 (2026-03-26)

## v0.1.0a10 (2026-03-26)

### Fix

- apply ruff format to orchestrator.py
- **cli**: display partial success teams in leaderboard and summary
- **orchestrator**: recover partial results when team fails mid-round
- **cli**: return proper exit codes from exec command based on team results

### Refactor

- **orchestrator**: remove unreachable except PartialTeamFailureError
- extract partial_team_ids property and recovery helper to reduce duplication
- **cli**: simplify exit code logic by removing intermediate variable

## v0.1.0a9 (2026-02-25)

### Feat

- **evaluator**: add execution_id, team_id, round_number to EvaluationRequest and BaseMetric.evaluate

### Fix

- **evaluator**: fix InvalidMetricNoEvaluate test to return None instead of valid MetricScore

## v0.1.0a8 (2026-01-28)

### Feat

- add Publish PyPI workflow to release.yml

## v0.1.0a7 (2026-01-27)

### Fix

- use key existence check instead of or operator for tool_settings
- tool_settings should be recognized at member level, not only under metadata

## v0.1.0a6 (2026-01-14)

### Feat

- propagate execution_id to Member Agent context

## v0.1.0a5 (2025-12-24)

### Feat

- skip model prefix validation for custom agents

## v0.1.0a4 (2025-12-23)

### Feat

- **orchestrator**: add on_round_complete callback parameter

## v0.1.0a3 (2025-12-16)

### Breaking Changes

- **evaluator**: Score constraints removed from `MetricScore.score` and `EvaluationResult.overall_score`
  - Custom metrics can now use any real-number values (negative, above 100, etc.)
  - **Migration**: Existing databases must be either recreated or migrated according to the procedure documented in [PR #55](https://github.com/mixseek/mixseek-core/pull/55)
  - Existing `BaseLLMEvaluation.score` field remains constrained to 0-100 for LLM output compatibility

### Feat

- **evaluator**: remove score constraints to support unlimited range (#55)
- **storage**: remove score constraints from AggregationStore

### Fix

- address code review feedback from gemini-code-assist
- Propagate MemberAgentResult.status to MemberSubmission (#59)
- **docs**: change deploy trigger from push to release and manual

## v0.1.0a2 (2025-12-08)

### Feat

- adopt commitizen for automated version management with PEP 440 compliance

### Fix

- replace result.stderr with result.stdout in CLI tests
- use streamlit in-process launch for uv tool install compatibility (#24)
- Use field-based filtering instead of env_prefix filtering
- Filter dotenv variables by env_prefix (Issue #2)

### Refactor

- address code review feedback for PR #25

## v0.1.0a1 (2025-12-04)

### Added
- Initial alpha release of MixSeek-Core
- Multi-agent orchestration framework with Leader/Member agent hierarchy
- Core CLI commands: `mixseek team`, `mixseek exec`, `mixseek init`, `mixseek config init`
- Configuration management system (TOML + environment variables)
- Streamlit-based web UI for orchestration execution and result visualization
- DuckDB integration for execution result storage and analysis
- Support for multiple AI models (Gemini, Grok)
- Multi-perspective search capability with 3 specialized teams (General, SNS, Academic)
- Evaluation system with customizable metrics (Coverage, Relevance, Novelty (LLMPlain-based), Clarity)
- Judgment system for multi-round refinement
- Comprehensive documentation (Getting Started, Advanced Guide, Configuration Reference)
- Docker support for development environments

### Fixed
- Documentation clarity improvements for Python version management
- DuckDB CLI installation guidance in getting-started-advanced.md
