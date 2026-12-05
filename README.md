# One image summing up 4 December 2026 world news (55 stories)

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/c/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/zhaoxm0518-sys/news-image-20261204/rank.svg)](https://make.fun/c/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/zhaoxm0518-sys/news-image-20261204/reward.svg)](https://make.fun/c/news-image-20261204)

Entry for the [make.fun](https://make.fun/c/news-image-20261204) competition
"Sum up 4 December's world news in one image" (news-image-20261204).

## The image

`entry.png` (1024×1024) sums up Friday 4 December 2026 in 55 verified stories:

- North America 9, Europe 8, Asia-Pacific 4, Middle East / Africa 4, Latin America 2
- Sports & Culture 28

Each story is one line with its source. Stories that happened on 3 December and
were first reported on 4 December are marked `(Dec 3*)`; the sports note states
that #28–#43 were played the evening of 3 Dec and reported 4 Dec, while
#44–#52 and #53–#54 were played on 4 Dec. The IRGC Hormuz claim (#22) is
rendered as a claim, with Reuters noting it could not be independently verified.

## The program

`main.py` is standard library only and uses no network. It checks that the
bundled `entry.png` is a valid PNG within the contest limits (≤1 MiB,
≤1024×1024) and copies it byte-identically to `/output/entry.png`.
