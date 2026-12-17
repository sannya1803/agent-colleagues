# Lessons learned

These come from the first days of running this setup in a real project, in December 2026. Each is a record of what happened, not a measurement.

**1. Test a new agent with answers you already hold.**
What happened: early answers looked right but could not be checked. Fix: the known-answer test, a run whose result Claude already has, matched from pasted output.

**2. Test once while the owner watches and once on the agent's timer.**
What happened: a cloud agent reached every site while the owner was in its window, and only GitHub when it ran on its own timer. Fix: the reach test runs twice.

**3. Give every deadline ask a fallback.**
What happened: the agent hit its 5-hour usage limit on day one and went quiet with jobs open. Fix: each deadline ask says what Claude does if no reply comes; an agent low on quota posts a 3-line note instead of going silent.

**4. Put the source next to every number.**
What happened: the agent spent much of its quota re-checking claims that had no source. Fix: every number carries a repo path and commit, a file and row, or a run log.

**5. "Show the output" binds Claude too.**
What happened: Claude stated an agent's network limit as fact on the strength of one failed download. Fix: Claude's claims about the agent need the same evidence as the agent's claims.

**6. When the owner removes one control line, remove only that line.**
What happened: Claude offered to drop safety rules the owner had not mentioned. Fix: the never-do list is the owner's; changes are line by line.

**7. Keep asks short.**
Goal, inputs, done when. Long step lists only when the method is itself the rule.

**8. One writer for the job list works, but it turns that thread into a relay.**
Fix: other threads post their own asks and tell the board owner, who only updates `JOBS.md`.

**9. The agent's comments appear under the owner's login.**
Fix: write down on day one that an agent's message is never the owner's approval.

**10. Moving the board is expensive.**
What happened: the board moved four times in a day and a half, each time a new owning thread took over. Fix: find the board by title, never by number, and avoid moves.

**11. Two writers picking "the next number" clash.**
It happened twice. Fix: only the board owner gives out numbers; everyone else uses `---`.

**12. More agents is not more output.**
What happened: a second agent was stood down within a day; the admin cost more than its work saved. Fix: start with one agent, as a reviewer. On day one the agent was very good as a reviewer (it caught a silent crash and three bugs) and costly as extra hands.
