# event

I was applying to **Y Combinator's Startup School Paris** (29 June 2026). The form is a
founder screen - are you really building, how far along, are you technical, what have you
shipped. Standard stuff.

So instead of filling it in by hand, I pointed a small agent at my own context and had it
draft every answer in my voice. This repo is that agent. The application it produced is the
one I actually submitted - it's in [`examples/`](examples/yc-paris-startup-school.md).

It's a small thing, but it's a fair sample of how I work: when there's a repetitive,
judgement-light task in front of me, I tend to build the thing that does it rather than do
the thing.

## How it works

```
context/freddie.md   →  everything true about me (the source of truth)
questions.yaml       →  the reverse-engineered application form
fill_application.py  →  reads both, drafts each answer, stitches the markdown
examples/            →  the output
```

The form is behind a YC login, so the agent doesn't submit anything - it drafts. Short
factual fields (name, links, stage) are filled verbatim from `questions.yaml`. Free-text
answers are drafted by Claude against the context file, with a system prompt that pins my
writing rules: first person, British English, lead with the idea, concrete over abstract,
no fluff, never invent a fact or a number.

## Run it

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=...        # or it reads ~/.claude/.env
python3 fill_application.py \
  --context context/freddie.md \
  --questions questions.yaml \
  --out examples/yc-paris-startup-school.md
```

Swap in your own `context/*.md` and `questions.yaml` and it'll draft an application for you.

## What this is, honestly

Not a product. A 150-line agent I wrote to fill in one form well, kept because it's a clean
little example of the pattern. The interesting work is in the context file and the writing
rules, not the code.

Built by [Freddie Chambers](https://github.com/freddiecaspian) - INSEAD MBA '26, Co-President
of the INSEAD AI Club, founder of NightDraft.
