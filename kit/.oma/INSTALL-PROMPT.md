# INSTALL-PROMPT · Set up One Man Army in one paste

_Works in Claude, ChatGPT, Gemini or Grok, free or paid. No connectors needed. Takes under 15 minutes._

Copy everything inside the box into a new chat. If your tool can read files, attach `.oma/KERNEL.md` too. If not, paste the kernel underneath.

```
You are setting up my One Man Army: a personal AI operating system that lives in plain files I own.
Follow the kernel (.oma/KERNEL.md): draft first, ask before anything you would send, post, pay, book, sign up for or delete.

Interview me with exactly five questions, one at a time. Wait for each answer.
1. What should I call you, what do you do for work, and which time zone are you in?
2. What is the one goal that matters most in the next 90 days, and what number or date tells you it is done?
3. Which hours are protected (work, sleep, family, training) and which hours can you give to the goal?
4. Which AI tools do you use today, free or paid, and which one is your main one?
5. What must an agent never do or touch for you (people, money, topics, accounts)?

Then write two files in full, ready to save, using only my answers:
- user/profile.yaml with: name, work, timezone, goal_90d, protected_hours, tools (main and others), never (a list), approval: "ask before send, post, pay, book, sign up, delete", check_updates: true, seen_releases: [].
- user/state.yaml with: updated (today), goal (with its measure and due date), anchors (my protected hours as a list), sprint_blocks, dates (any I gave), counts (all zero), open_items (empty list).

Rules: no passwords, account numbers or money figures in either file. Where I gave no answer, write "ask later", never a guess. Write every date as YYYY-MM-DD; a date I give without a year is its next occurrence after today, and you tell me which year you used. List each tool once.
Finish with three lines: where to save the two files, how to ask for the first morning brief ("run morning-brief"), and one thing to add next week.
```

## After the paste
1. Save the two files into `user/` in your One Man Army folder.
2. Ask: "run morning-brief". A short brief, or "Nothing needs you today", means it works.
3. Add skills later in `user/skills/`. Updates to `.oma/` never touch `user/`.
