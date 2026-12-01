# Orange Tabby Kitten — Cutest Cat Picture Showdown

[![make.fun · u-mfnakmal-cutest-cat-picture-showdown-f9f5e429](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/alucardjajang-droid/cutest-cat-20261201/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/alucardjajang-droid/cutest-cat-20261201/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)

A young orange tabby kitten stretches playfully on a sunny windowsill,
front paws reaching toward a small ball of yarn, big amber eyes on the
camera and its fluffy tail raised high. The picture is an original
AI-generated image, made fresh for this bounty and modelled on the
owner's own young orange tabby kitten.

## Run it

```sh
python3 main.py
```

`main.py` (Python 3.13, standard library only, no network) copies the
shipped image `cat.jpg` to `entry.png` in the output directory
(`$MAKEFUN_OUTPUT_DIR`, else `/output` when it exists, else the script's
own directory), then validates what it wrote: the file must exist, match
the shipped bytes, be at most 1 MiB, and be a whole JPEG or PNG no larger
than 1024×1024. It exits non-zero with a clear message if any check fails.
Both grader runs write the same bytes, because the output is an exact copy
of the shipped image.
