# Candidate developer horror stories

Scores are 1–5. The four scores cover nightmare realism, scare payoff, scariness, and memorability, in that order.

1. I found the production-only bug in the backup job when the outage dashboard showed our last copy disappearing in real time.
   Scores: realism 5, payoff 5, scariness 4, memorability 5. A plausible production-only failure destroys the safety net as the team watches.

2. The Friday deploy passed, then the logs showed it had been quietly deleting one customer at a time since midnight.
   Scores: realism 5, payoff 4, scariness 4, memorability 4. A routine deploy hides a gradual, hard-to-notice data loss.

3. I pushed the fix for the production-only bug, and the error report came back from a server we had decommissioned years ago.
   Scores: realism 4, payoff 5, scariness 5, memorability 5. A familiar bug reveals an impossible-seeming server still running old code.

4. The database had no backup, so I restored last night's snapshot and watched the missing rows appear in today's audit trail.
   Scores: realism 5, payoff 4, scariness 4, memorability 4. The recovery exposes that the supposedly lost data is still being changed.

5. My password appeared in a public repository for six minutes, and the first login alert came from inside our office.
   Scores: realism 5, payoff 5, scariness 5, memorability 5. A real credential leak ends with a local intruder, making the threat immediate.

6. I ran the cleanup command from the wrong folder, and the prompt asked whether I also wanted to erase the mounted production volume.
   Scores: realism 5, payoff 4, scariness 4, memorability 4. A plausible destructive command reaches toward production with one more confirmation.

## Provisional winner

I found the production-only bug in the backup job when the outage dashboard showed our last copy disappearing in real time.

It names a recognizable production-only failure and turns the missing safety net into a visible, immediate countdown. The payoff is clear and chilling without needing extra setup.

## Round 2

7. The migration passed every check, then the rollback restored the old code against the new schema and locked us out of every account.
   Scores: realism 5, payoff 5, scariness 4, memorability 4. A schema mismatch during rollback is credible, and the lockout makes the failure immediate.

8. I revoked the contractor's access, but our nightly build still sent the source map to the address in his old config.
   Scores: realism 4, payoff 4, scariness 4, memorability 4. Stale build configuration can leak code after offboarding, with a specific and unsettling destination.

9. The cache invalidation worked, and the dashboard refreshed to show that every user's private draft was now public.
   Scores: realism 4, payoff 5, scariness 5, memorability 4. A familiar cache mistake becomes a sudden, personal privacy disaster.

10. My test script passed locally, then CI emailed the whole company the unreleased salary spreadsheet it found in the fixtures.
   Scores: realism 5, payoff 5, scariness 4, memorability 5. Accidentally distributing sensitive test data through automation is plausible and painfully concrete.

11. The certificate rotation succeeded, but the only service still using the old key was the one that unlocks the hospital's backups.
   Scores: realism 4, payoff 5, scariness 5, memorability 5. A routine security change strands the backups behind an expired dependency, raising the stakes sharply.

## Round 2 head-to-head

The benchmark for every matchup is the Round 1 provisional winner: “I found the production-only bug in the backup job when the outage dashboard showed our last copy disappearing in real time.” The judge criteria are applied in their stated order; a candidate advances only when it wins that matchup.

- Candidate 7 vs. provisional winner: the rollback/schema failure is a recognizable developer nightmare, but the provisional winner's production-only backup failure is equally concrete and its real-time disappearance gives a more chilling payoff. Provisional winner advances.
- Candidate 8 vs. provisional winner: both describe credible operational failures, but the provisional winner makes the consequence visible in the sentence, while the stale source map payoff is less immediate. Provisional winner advances.
- Candidate 9 vs. provisional winner: a public-draft exposure is a recognizable nightmare and has a sharp payoff, but it leans on a less universal cache failure; the provisional winner is stronger on realism and its last-copy countdown lands just as clearly. Provisional winner advances.
- Candidate 10 vs. provisional winner: both are believable and specific; the accidental salary email is memorable, but the provisional winner's disappearing final backup gives the more chilling one-sentence payoff. Provisional winner advances.
- Candidate 11 vs. provisional winner: both have strong stakes, but the hospital backup key is a somewhat narrower setup, while the provisional winner names a common production failure and gives an immediate, unmistakable consequence. Provisional winner advances.

## Final winner

I found the production-only bug in the backup job when the outage dashboard showed our last copy disappearing in real time.

It wins all five head-to-heads on the higher-priority criteria: the production-only failure is recognizable, and watching the final backup disappear gives the sentence a clear, chilling payoff.
