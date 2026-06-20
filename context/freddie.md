# Context: Freddie Chambers

A single source of truth the agent reads to draft an application in my voice.

## Who I am

Freddie Chambers. INSEAD MBA, Class of 2026 (based between Fontainebleau and London).
An MBA who builds rather than slide-decks. I run most of my life and most of my building
through Claude, and I ship real things.

- LinkedIn: https://linkedin.com/in/freddiechambers
- GitHub: https://github.com/freddiecaspian
- Email: freddiecaspian@gmail.com

## What I'm building right now

**NightDraft** — AI that writes a restaurant's booking emails in the owner's own voice.
The hard enquiries (a table of 13, a proposal, a dietary minefield) are too bespoke for
OpenTable-style tools, so they still land in a human inbox and eat the owner's evening.

How it works: I sat with one London restaurant — Lorne, in David Carter's group
(Restaurateur of the Year 2025; sister restaurant Oma holds a Michelin star) — and pulled
apart 24 of their real enquiry threads: how the owner triages, what she'll bend on, what she
won't, how she prices a group, how she says no without losing the booking. I encoded that
judgement into a hand-written "playbook". The system reads each new enquiry, drafts a reply
that greets the guest by name and sounds like her, and — the part I care about — every draft
declares the decisions behind it. A verifier checks those decisions against her hard rules
(capacity, prices, hours) before anything reaches her. Anything unusual is flagged to a human
rather than guessed.

It's live in production: both inboxes wired, drafting real bookings. And it's a one-person
operation — I wrote the code and I run the customer. Founder, engineer and support desk.

## Things I've shipped

- **GrapeSnap** — a native iOS wine app I took from idea to the App Store on my own
  (https://apps.apple.com/app/grapesnap/id6760935544). I cold-emailed Chris Barton, founder
  of Shazam, and he ended up shaping the architecture and product direction.
- **My personal operating system** — the agentic infrastructure that runs my life. A custom
  Claude Code setup wired into ~12 APIs (AWS, Anthropic, ElevenLabs, Google Mail/Maps/Calendar,
  Telegram, Playwright, Perplexity), MCP servers, custom skills and hooks, sitting on top of a
  7,500-note Obsidian vault. An autonomous Mac Mini "dispatcher" polls my inbound captures
  every 60 seconds and routes each one through Claude into the right workflow — drafting
  replies, filing notes, booking things, scoring what's urgent. Built and maintained by me.
- **/redeck** — a Claude Code slash command that renders a finished, editable deck end to end:
  it scouts a brand, runs a design "shotgun" of variants, and hill-climbs the best one against
  a scored rubric. (Public explainer: github.com/freddiecaspian/redeck-explainer.)
- **Open-sourced INSEAD course-prep** — `/insead` and `/insead-prep`, slash commands that turn
  course PDFs into structured notes and ElevenLabs podcasts overnight. I open-sourced the
  automation so classmates run it on their own course load (github.com/freddiecaspian/insead-ai-toolkit).
- **/evaluate** — an AI design critic for Claude Code that spawns fresh evaluator agents to
  score and iterate on live apps through Playwright. Also open-sourced
  (github.com/freddiecaspian/evaluate-skill).

## INSEAD AI Club

Elected Co-President (co-head) of the INSEAD AI Club — now the school's most active student
society. I renegotiated the cohort's enterprise Claude licence after an internal tool-usage
survey named it the favoured tool, and the school's Learning Experience leadership and CTO
asked me to design the 10 hours of mandatory AI training every incoming MBA cohort now
completes.

## Before INSEAD

Eight years at WPP. I was recruited from the agency side to build WPP's first network-wide
CRM from a standing start, then ran the three-year rollout: 1 to 8 agencies, 1,200 users,
82% of network revenue, $160M+ in tracked pipeline — the fastest WPP global programme of its
kind. Earlier, Chief of Staff to the CEO at T&Pm (WPP creative agency), where I built the
Amazon relationship that became one of the world's largest media accounts.

## How I build

Python, SwiftUI, Node.js, SQL. Claude Code, the Anthropic API, AWS, ElevenLabs, MCP,
Playwright. Salesforce (triple-certified).

## One line about me

Most likely to "Claude his way through his MBA".
