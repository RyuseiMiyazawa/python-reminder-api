# python-reminder-api

リマインダー一覧を返すシンプルな Python HTTP API です。

## 実行

```bash
PYTHONPATH=src python3 -m reminder_api.server
```

## エンドポイント

- `GET /health`
- `GET /reminders`

## テスト

```bash
PYTHONPATH=src python3 -m unittest discover -s tests
```
