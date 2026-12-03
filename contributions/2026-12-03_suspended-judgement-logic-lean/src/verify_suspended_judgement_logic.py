"""Exact-Q audit for arXiv:2612.03883 (Khashayar Irani):
Suspended judgement as derivative epistemic neutrality: exact 4-state
(accept, reject) attitude space has 3 consistent states {Accept, Reject, Suspend}
and 1 inconsistent state (True, True), with suspension uniquely characterized by
absence of both commitments."""
import hashlib

def main():
    checks = []
    states = [(a, r) for a in (False, True) for r in (False, True)]
    consistent = [(a, r) for (a, r) in states if not (a and r)]
    suspended = [(a, r) for (a, r) in consistent if not a and not r]
    assert len(states) == 4 and len(consistent) == 3 and suspended == [(False, False)]
    checks.append("epistemic_states=4,consistent=3,unique_suspended=(F,F)")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SUSPENDED_JUDGEMENT_LOGIC:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
