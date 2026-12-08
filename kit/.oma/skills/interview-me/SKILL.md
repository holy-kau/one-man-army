---
name: interview-me
description: Five questions, one at a time, that write or refresh user/profile.yaml and user/state.yaml. Use on day one, or when your goal, hours or tools change.
owner: Your agent
---

# Interview me

## Steps
Ask exactly these five questions, one at a time. Wait for each answer.
1. What should I call you, what do you do for work, and which time zone are you in?
2. What is the one goal that matters most in the next 90 days, and what number or date tells you it is done?
3. Which hours are protected (work, sleep, family, training), and which hours can you give to the goal?
4. Which AI tools do you use, free or paid, and which one is your main one?
5. What must an agent never do or touch for you (people, money, topics, accounts)?

Then write both files in full, using only the answers:
- `user/profile.yaml`: name, work, timezone, goal_90d, protected_hours, tools (main, others), never (a list), approval ("ask before send, post, pay, book, sign up, delete"), check_updates (true), seen_releases ([]).
- `user/state.yaml`: updated (today), goal (what, measure, due), anchors, sprint_blocks, dates, counts (all zero), open_items ([]).

Refreshing: show what would change, line by line, and write only after a yes. Keep anything the user did not mention.

## Off limits
No passwords, account numbers or money figures in either file. No answer: write "ask later", never a guess. Dates as YYYY-MM-DD; a date without a year is its next occurrence after today, and say which year you used.

## Done
- [ ] Both files written in full, every value from the user's own words.
- [ ] Closing line: where the files live, and "Say: run morning-brief".
