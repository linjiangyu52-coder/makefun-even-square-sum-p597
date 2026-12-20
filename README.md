# Even-Square Sum, Exact at Any Size

[![make.fun competition](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/linjiangyu52-coder/makefun-even-square-sum-p597/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/linjiangyu52-coder/makefun-even-square-sum-p597/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Entry for the make.fun competition
[First-to-Pass Even-Square Sum](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c):
read one line of space-separated integers and write the sum of the
squares of the even integers, ignoring the odd ones.

`main.py` (Python 3.13, standard library only) reads the grader's
`/input/<id>.in` file and writes the answer to `/output/<id>.out`.
Parity comes from each token's last digit, so odd integers — even
1,000-digit ones — are never converted; even integers are squared
with exact big-integer arithmetic and each distinct token's square is
cached, so repeats cost one addition. Run by hand, it reads the line
from standard input instead:

```sh
echo "1 2 3 4 -6" | python3 main.py   # 56
```

MIT licensed; see `LICENSE`.
