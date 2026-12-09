#!/usr/bin/env python3
"""72-Hour Zero-Capital $500 Playbook — program/v1 entrypoint.

Writes one short step-by-step playbook to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when the grader sets it). The playbook
shows a solo developer with $0 upfront capital and an AI coding
assistant how to earn a first $500 within 72 hours, paid on completion:
a $250 contact-form fix sold to local plumbers and electricians, two
clients, half upfront on Stripe, the balance on delivery.

Stdlib only. No network, no temp files, deterministic: the same bytes
on every run.
"""

import os

PLAYBOOK = (
    "Sell a $250 '24-hour contact-form fix' to local plumbers and "
    "electricians. Hours 0-8: on Google Maps list 100 plumbers in your "
    "city and open each website; flag the 20 whose contact form 404s, "
    "mails to a dead address, or is missing. Email each owner a "
    "screenshot of their own broken form plus one line: '$250, fixed "
    "and live in 24 hours, half upfront on Stripe.' Expect 18 "
    "no-replies; 2 yeses is a 10% hit rate. 2 x $250 = $500. Hours "
    "8-24: collect $125 from each, then your agent rebuilds the form, "
    "wires it to the owner's email, adds an auto-reply text, and tests "
    "it. Hours 24-72: deliver both fixes and collect the second $125 "
    "from each on delivery. Start-up cost: $0, free tools and Gmail. "
    "First action today: list 20 plumbers and email the first 5 owners "
    "before lunch."
)


def main():
    # Zero-defect pre-check: the sealed scorer only judges UTF-8 text
    # of 1 to 1000 characters that is not whitespace alone. Refuse to
    # write anything outside that window instead of shipping it.
    if not PLAYBOOK.strip():
        raise SystemExit("playbook is whitespace only")
    if not 1 <= len(PLAYBOOK) <= 1000:
        raise SystemExit(
            "playbook is %d chars, outside the 1-1000 window"
            % len(PLAYBOOK)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = PLAYBOOK.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
