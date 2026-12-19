Most "AI SEO" content fails for one reason: it sounds confident and has no receipts.

As part of my @Future Interns SEO + AI + Prompt Engineering task, I picked a real local business, The Shvet Salon & Academy in Vadodara, and set myself one rule: nothing goes into an article unless I can point to a public source for it.

THE PROBLEM
A salon's ranking problem isn't "write more blogs". It's:
→ one-off AI prompts that give different results every time
→ articles that cannibalise each other for the same keyword
→ invented prices, ratings and awards that destroy trust
→ nothing a client or reviewer can actually check

HOW I SOLVED IT
1️⃣ Research: 33 keyword candidates, each labelled by search intent (info / commercial / transactional / local)
2️⃣ Plan: a topic cluster, 1 pillar page + 5 supporting pages, one keyword per page, with an internal-link ledger
3️⃣ Prompts: a master prompt + 11 chained prompts (Role → Context → Task → Rules → Output → Self-check). Only the client brief changes per client
4️⃣ Write: ~11,500 words across 6 articles, with H1-H3 structure, FAQs, local SEO (NAP, GBP, service + area pairs) and JSON-LD schema
5️⃣ Prove: scripts that lint the SEO rules, check every salon claim against a verbatim public quote, and 18 tests that must reject 12 deliberately broken pages

THE PROOF (screenshots attached, all runs are live)
✅ 6 pages · 0 lint errors
✅ 18 claims · 34 verbatim evidence quotes · 0 failures
✅ 18 tests pass; a CI workflow runs them on every push

WHAT IT REFUSED TO INVENT
No prices. No ratings. No stylist name and no street address, because neither is published anywhere I could find. Instead they sit at the top of a "facts to verify" list for the owner. It also flagged a conflict (14+ vs 18+ years of experience) rather than silently picking one.

Honest note: this is a learning project built from public data. The salon hasn't reviewed it, and the website I found in their academy bio wasn't reachable from my environment.

WHAT I TOOK AWAY
Prompt engineering isn't clever wording. It's constraints, structure and checks you can run.

Everything is open source: prompts, content, scripts and a step-by-step README so you can reuse it for your own client 👇
🔗 https://github.com/Dhruv-patel0506/FUTURE_PE_03

Thank you @Future Interns for the task. If you run a local business or an agency, I'd love your feedback.

#FutureInterns #SEO #PromptEngineering #AI #LocalSEO #ContentMarketing #GitHub
