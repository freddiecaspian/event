# Application - Y Combinator, Startup School Paris (29 June 2026)

## Fields

- **First name:** Freddie
- **Last name:** Chambers
- **Email:** freddiecaspian@gmail.com
- **City:** Fontainebleau & London
- **LinkedIn:** https://linkedin.com/in/freddiechambers
- **GitHub:** https://github.com/freddiecaspian
- **Role:** Founder (solo)
- **Technical:** Yes - Python, SwiftUI, Node.js, SQL; Claude Code, Anthropic API, AWS, MCP
- **Student:** INSEAD MBA, Class of 2026
- **Company name:** NightDraft
- **Company URL:** https://github.com/freddiecaspian
- **Stage:** Live in production with first customer (pilot). Solo founder, pre-revenue.
- **Team size:** 1
- **Heard via:** Y Combinator on X, and the INSEAD founder community

## Answers

### What are you working on? Explain how it works.

NightDraft: AI that writes a restaurant's booking emails in the owner's own voice.

Restaurants still get the hard enquiries by email - a table of 13, a proposal, a guest with six dietary restrictions. OpenTable can't touch these. They land in the inbox at 10pm and eat the owner's evening.

I started with one restaurant: Lorne, in David Carter's group (Restaurateur of the Year 2025; sister restaurant Oma holds a Michelin star). I pulled apart 24 real enquiry threads - how the owner triages, what she'll bend on, how she prices a group, how she says no without losing the booking. That judgement is encoded in a hand-written playbook.

The system reads each new enquiry, drafts a reply that greets the guest by name and sounds like her, and - the part I care about - every draft declares the decisions behind it. A verifier checks those decisions against her hard rules before anything reaches her. Anything unusual is flagged to a human rather than guessed.

Both inboxes are wired. It's drafting real bookings now. It's a one-person operation: I wrote the code and I run the customer. Founder, engineer and support desk.

### What is the most impressive thing you have built or done?

Start at github.com/freddiecaspian - it's the fastest way to see what I actually ship.

The headline this year: I was elected Co-President (co-head) of the INSEAD AI Club, now the school's most active society. I renegotiated the cohort's enterprise Claude licence, and the school's Learning Experience leadership and CTO asked me to design the 10 hours of mandatory AI training every incoming MBA now has to complete.

The builds I'm proudest of:

- **NightDraft** (above) - live in production, encoding one restaurateur's judgement into a system that drafts and self-checks her booking replies.
- **GrapeSnap** - a native iOS wine app I took solo from idea to the App Store (apps.apple.com/app/grapesnap/id6760935544). I cold-emailed Chris Barton, founder of Shazam; he ended up shaping the architecture.
- **/redeck** - a Claude Code command that builds a finished, editable deck end to end: scouts a brand, runs a "shotgun" of design variants, then hill-climbs the best one against a scored rubric.
- **Open-sourced INSEAD course-prep** - `/insead`, a command that turns course PDFs into structured notes and audio podcasts overnight. I open-sourced it on GitHub so classmates run it on their own course load. (My `/evaluate` design-critic skill is open too.)

I'm an MBA who builds rather than decks.

### Tell us how you work: your personal operating system.

I run my life on a 7,500-note Obsidian vault wired to an agentic Claude Code setup. An autonomous Mac Mini polls my inbound captures every 60 seconds; when something lands - an email, a voice note, a task - a dispatcher routes it through Claude into the right workflow: drafting replies, filing notes, booking things, scoring what's urgent.

Under it sit roughly 12 APIs (AWS, Anthropic, ElevenLabs, Google Mail/Maps/Calendar, Telegram, Playwright, Perplexity), MCP servers, and custom skills and hooks. I built and maintain all of it myself.

The point isn't automation for its own sake - it's that the system handles the routing so I spend my attention on the calls that actually need judgement. NightDraft grew straight out of this: same architecture, pointed at someone else's inbox.

### Why do you want to attend Startup School Paris?

NightDraft is live - real enquiries, real drafts, one London restaurant. The next step is the bit I know least: turning a working product into a company. Does the playbook model scale to a second restaurant? Is this a feature or a business?

Startup School Paris puts me in a room with founders who have actually crossed that gap, and with YC partners who will tell me plainly when I'm wrong. I'm mid-MBA, so I have time now I won't have in a year. Product exists, distribution doesn't yet, and closing that gap is exactly what I came for. Half the value is the people in the room.

### Anything else? A fun fact is welcome.

Most likely to "Claude his way through his MBA" - I run most of my life and most of my building through Claude. This application included: I pointed a small agent at my own context and had it draft every answer. The code is on my GitHub, repo `event`.
