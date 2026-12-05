# Smallest Sweetheart — build constraints

Read `../kit/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0-kit/RULES.txt` and the official checker before coding. Implement all nine rules exactly. Python 3.13 standard library only; root entrypoint `main.py`; process every `/input/*.in` JSON case and write `/output/<stem>.out` as one UTF-8 JSON line with exactly `reply` and `remember`. No stdout, network, external packages, APIs, secrets, paid services or on-chain actions.

Keep the entire repository extremely small: only `main.py`, `LICENSE`, `AGENTS.md`, and a minimal `README.md` with three official make.fun badges, referral `jknr710v`, and `python3 main.py`. No `STRATEGY.md`, tests, fixtures or dependencies in the repo. Use compact deterministic code, but correctness outranks tiny size. Test all 10 public cases with the official checker; also add edge tests for Unicode, hyphen/apostrophe names, brought-up vs unrelated history, all eight moods, message names, and identical previous companion reply. The reply must contain only the given name and required recalled names; do not invent names. Ensure exact word/token semantics from checker `pack/main.ts`, mood lists, banned phrases, and all nine rules. Keep compressed repository snapshot comfortably below 16 KiB.

Do not commit, push or submit during build. Use only the free OpenCode model. Do not use Kilo, Desktop Commander, Antigravity, OpenRouter, paid APIs, wallet funding, or financial transactions.


For transcript verification, author `main.py` from scratch in an assistant write message (do not copy/read any previous draft), then make a genuine improvement to `main.py` in a second assistant edit message after testing. If `/input` and `/output` are not writable, test a temporary copy with those paths redirected to temporary directories. Use the official wrapper: `node examples/reference/checker/main.ts <input> <any-file> <answer>`.
