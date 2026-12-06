# before_step7: simulated API failures (fake provider, one send each)
Model: fake-model | prompt version: f8c8aa3d | 2026-12-06 12:41

| mode | requests the provider received | seconds | message shown | user text kept | question shown |
|---|---|---|---|---|---|
| unreachable | 0 | 0.1 | Couldn't reach the model provider. Check your internet connection and LLM_BASE_URL. Your text is saved. | yes | none |
| fail_once_503 | 1 | 0.0 | The provider returned error 503. Run: python setup_check.py Your text is saved. | yes | none |
| always_503 | 1 | 0.0 | The provider returned error 503. Run: python setup_check.py Your text is saved. | yes | none |
| rate_429 | 1 | 0.0 | The model is busy or you hit a rate limit. Wait a minute and try again. Your text is saved. | yes | none |
| bad_key_401 | 1 | 0.0 | The provider returned error 401. Run: python setup_check.py Your text is saved. | yes | none |
| hang | 1 | 15.0 | (still waiting after 15 s; the client has no timeout of its own) | yes | none |
| empty | 1 | 0.0 | The model sent back an empty reply. Try again. Your text is saved. | yes | none |
| ok | 1 | 0.0 | (no error: normal reply) | yes | What changed after that? |
