# Build log — Funniest Error Message for Real Life Wins

Line: "Error 402: Payment Required — the vending machine took your money and kept the snack as a tip." (94 chars, 18 words, 96 bytes UTF-8)

## Candidates (scored against the judge's 5 criteria, IN ORDER)
1. Everyday human problem, single sentence. 2. Joke lands on first read. 3. Error code realistic, deadpan, feeds the joke. 4. Tight, ≤25 words, funniest words late. 5. Good-natured.

- A 404 Monday motivation ("Error 404: Motivation not found...") — worn-out pun, loses at (2)/(3): the code is the joke, not the feed.
- B 418 teapot houseplant — the code interrupts the plant joke, loses at (3).
- C 503 elevator/stairs complaint — decent, but "stairs filed a complaint" is a second joke competing with the code.
- D 0x7B keys — muddled logic, loses at (2).
- E 403 fridge 2 a.m. — the code (Forbidden) does not fit an empty fridge, loses at (3).
- F 408 room ("...the reason has expired") — strong: code maps perfectly, but needs a half-beat to map reason→request, and the forgotten-room premise is one the 1,791-entry field will repeat often.
- G 507 phone photos ("kept the 47 blurry ones") — strong and specific, but the code is context, not the punchline; loses at (3) to F/Q.
- H 504 Wi-Fi password — 504 does not fit auth, loses at (3).
- I 409 socks ("only one came out") — very strong, but the missing-sock premise is the most familiar joke in the field.
- K 429 toddler "why" x38 — perfect code mapping, but recognition is narrower (parents only), loses at (2) to Q.
- L 502 alarm snooze — code does not fit, loses at (3).
- M 500 brain stopped responding — generic code, loses at (3).
- N 413 suitcase ("only because you sat on it") — very strong, concrete image; loses narrowly to Q at (2): the gag needs picturing, Q lands instantly.
- O 401 cat revoked typing privileges — perfect code mapping, but recognition narrower (cat owners), loses at (2).
- P 416 blanket too short — obscure code slows the first read, loses at (2).
- R 423 bathroom door locked, nobody inside — good, but 423 is less known than 402, loses at (2).
- Q 402 vending machine — CHOSEN. "Error 402: Payment Required — the vending machine took your money and kept the snack as a tip." Instant scene on first read (2); the code's irony IS the joke — you paid, it still demands payment (3); 18 words, punchline "kept the snack as a tip" at the very end (4); pokes at the machine, not a person (5).

## Pass 1
Plain write of LINE to $MAKEFUN_OUTPUT_DIR/entry.txt. Tests: 2 runs into separate temp dirs, byte-identical.

## Pass 2
Genuine improvement edit: runtime gate assertion (1–180 chars / single line / non-blank / ≤25 words, per the competition gate + brief) + post-write read-back check. Tests: 2 runs byte-identical, gate passes, mode 0644.
