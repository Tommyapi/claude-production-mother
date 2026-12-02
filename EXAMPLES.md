# Where each rule came from

These are real incidents from a one-person company that runs most of its operations through Claude Code agents: outbound sales, content, websites, a model API relay, support bots. Names and numbers are generalized; the failures are not.

## Rule 1: the real goal

**What happened.** The owner asked for a "nicer intro clip". The agent made a stylized cartoon version. The owner had already posted a reference clip in a group chat: real face, white outline, black background. The agent never looked for it.

**What changed.** Before any creative work, the agent finds the reference first. "Done" means "matches the reference," not "I think it looks good."

## Rule 2: search before you build

**What happened.** The agent was asked for a way to rotate between several Claude accounts. It started from a tool name it remembered and missed a newer, stronger project in the same category.

**What changed.** Search queries describe the need ("switch between multiple accounts, updated in the last 60 days"), never a candidate name. The plan lists the top 3 to 5 options with stars and last-update dates before picking one.

## Rule 3: decide; check before saying "blocked"

**What happened.** Twice, an agent reported "blocked: missing credentials for platform X". Both times the credentials were already in the local vault. The agent had never searched it.

**What changed.** Before any "blocked" message, the agent must search the handoff notes, the credential index and the project memory, and list where it looked. Most "blocked" claims disappeared.

## Rule 4: evidence layers

**What happened.** A posting script printed `SENT`. The post was over the 280-character limit, so the Post button was greyed out and nothing went out. Another time, after an image was attached, the button moved and the script clicked empty space. It also printed `SENT`.

**What changed.** A post counts only when the agent reads it back from the public profile. "Clicked send", "saw a toast" and "post count +1" are separate layers, and none of them counts as published.

**What happened.** A content generator passed code review and its test suite. It was rolled back on launch day because the real output carried less information than the old version.

**What changed.** Programs that produce content get a full dry run on real data, with the output compared side by side against the previous version, before they replace anything live.

## Rule 5: find the layer

**What happened.** A broken environment kept getting patched downstream: one wrapper here, one retry there. Each patch hid the symptom and created a new one.

**What changed.** Fix the environment itself, compare it with a known-good machine, and revert broken approaches instead of patching them.

## Rule 6: mechanize

**What happened.** A safety hook was registered as `python script.py`. On that machine, bare `python` resolved to nothing useful, and the hook "passed" 1,918 calls without running once.

**What changed.** Hooks use absolute interpreter paths, and every enforcement hook has a test that proves it can block something.

**What happened.** Reviewer subagents were launched after every small change. A usage check showed they were consuming about half of the subscription quota.

**What changed.** Routine changes are verified by running real checks. Fresh-context reviewers are reserved for large, security-sensitive or about-to-ship work.

## Rule 7: nothing stale

**What happened.** An agent told the owner to click a menu item that the platform had removed months earlier. The instruction came from an old doc.

**What changed.** UI paths, prices and versions need a source from the last 30 days, and the date goes in the message. If the agent can open the real UI, it looks first.

**What happened.** A working file still carried an old instruction that the owner had since reversed. The agent followed the file and deleted a video the owner wanted kept.

**What changed.** The latest user decision beats any file. When they conflict, the agent fixes the file on the spot and says which file it changed.

## Rule 8: report the result

**What happened.** The owner, who is not technical, kept getting status reports full of commands, file paths and "should I do A or B?" His reply: "I don't understand any of this. Don't ask me. I want results."

**What changed.** Reports open with the outcome and whether he needs to do anything. Process stays out unless he asks.
