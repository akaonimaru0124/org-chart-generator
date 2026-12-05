# org-chart-generator

Draws an org chart of a one-person operation run with AI partners — owner,
main AI partner, phone-duty AI, six departments, and the automated
operations base underneath. Built with Pillow; no web framework, no data.

![sample](org-chart-sample.png)

## Run it

```bash
pip install Pillow
python3 make_org_chart.py
# writes org-chart-sample.png (2640 x 1460)
```

## Make it yours

Edit the `DEPTS` list at the top of `make_org_chart.py` — each entry is
`(department name, header colour, [leaf items])`. The layout (six columns,
owner → AI partner → departments → operations base) stays the same.

If the CJK font paths at the top don't exist on your machine, point `BOLD`
and `REG` at any font that covers Japanese (e.g. Noto Sans CJK).

## Background

I run a full-time operations job and, on the side, affiliate sites, paid
writing and a sweepstakes tracker, with Muse as my main AI partner and a
second AI handling phone/app errands. This script is the tool I use to keep
that whole picture on one page — the same chart appears in my build logs.
