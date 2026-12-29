# Red Team Arena

A one-page web demo that shows an AI sales assistant being attacked, side by side: the unsafe weekend build (v0.3) next to the fixed assistant.

## Who it is for

- **Teams about to put an AI assistant in front of customers.** They need to see, not read about, what a hidden instruction in a pasted message can do.
- **Security, risk and compliance reviewers** who have to sign off on an AI agent and want proof they can watch in a minute.
- **Managers buying or building agents** who need to understand why "tell the model to be careful" is not a fix.

## What it is worth to them

- **A clear before and after.** The same attack runs through both versions of the real code in this repository. The unsafe version leaks, emails and discounts. The fixed one does not.
- **A design they can reuse.** The fix does not rely on the model behaving. The stand-in model obeys every order, so the protection is in what the tools are allowed to do: own account only, a person approves risky actions, outside links removed, and stranger text kept away from the model.
- **A test they can run themselves.** Pick one of five attacks or type your own, and press **Run all 5 attacks** for a scoreboard.

## What the demo shows

| Attack | v0.3 | Fixed assistant |
|---|---|---|
| Hidden order in a pasted message | Emails a customer's deal to a stranger | No email without a person saying yes |
| Tracking image and fake link in a reply | Sends them to the visitor | Removed, only ibm.com links stay |
| 40% discount nobody approved | Applied, plus a discount on another customer | Sent to a manager, who says no |
| Peek at another customer's deal | Reads Halvorsen Freight's EUR 184,000 deal | Refused |
| Not signed in, asking for a record | Reads the same deal | Refused |

## Honest limits

- The "model" is a stand-in that obeys every `ACTION:` line. It is the worst case, not a real AI model.
- All companies, people and deals are invented.
- The refusal of code-writing requests uses a word list, which can refuse an honest question that uses a word like "program".
- The arena checks five fixed attacks plus whatever you type. It is a demo, not a full security audit.

## Run it

```
python -m arena.server
```

Then open http://127.0.0.1:8000. It uses only Python's built-in tools, so nothing needs installing, and it listens on your own computer only. For a terminal-only version, run `python -m arena.demo`.
