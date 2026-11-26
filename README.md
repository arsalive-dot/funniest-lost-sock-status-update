# Funniest Lost Sock Status Update

[![Competition](https://make.fun/badge/u-eager-stork-81-9647-funniest-lost-sock-status-update-4b1fa3ce.svg)](https://make.fun/c/u-eager-stork-81-9647-funniest-lost-sock-status-update-4b1fa3ce)
[![Rank](https://make.fun/badge/u-eager-stork-81-9647-funniest-lost-sock-status-update-4b1fa3ce/arsalive-dot/funniest-lost-sock-status-update/rank.svg)](https://make.fun/c/u-eager-stork-81-9647-funniest-lost-sock-status-update-4b1fa3ce)
[![Reward](https://make.fun/badge/u-eager-stork-81-9647-funniest-lost-sock-status-update-4b1fa3ce/arsalive-dot/funniest-lost-sock-status-update/reward.svg)](https://make.fun/c/u-eager-stork-81-9647-funniest-lost-sock-status-update-4b1fa3ce)

A status update from a lost sock, in 120 characters or fewer, for the
[make.fun](https://make.fun/c/u-eager-stork-81-9647-funniest-lost-sock-status-update-4b1fa3ce)
competition "Funniest Lost Sock Status Update".

## The status update

> I'm behind the dryer, living my best life as a lint-covered hermit. Tell my pair I never loved them anyway.

107 characters. The sock is not pining for its missing partner — it has
moved on behind the dryer, and its breakup note is the punchline.

## How it works

`main.py` (Python 3, standard library only) writes the status update to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`) deterministically —
via a temporary file plus `os.replace`, with mode `644`. It self-checks the
gate first: the entry must be 1–120 characters and not only whitespace.

Run it:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
