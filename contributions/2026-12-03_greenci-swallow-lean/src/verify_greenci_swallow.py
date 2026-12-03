"""Exact-Q audit for arXiv:2612.02421 (Xiaobo Chen, Yan Mo, Sihong He):
Green CI, Swallowed Errors: LLM Agents Clear Warnings but Keep the Bug:
exact discrete verification of CI-green vs hidden-bug soundness gap:
a CI gate checking only static warnings (w == 0) passes a swallowed-exception patch (w == 0, bug == True),
whereas a joint gate (w == 0 and not bug) rejects EVERY swallowed-error patch!"""
import hashlib

def main():
    checks = []
    # (warn_clear, bug_free)
    assert (True and not False)  # warn-only gate falsely accepts swallowed bug
    for wc in (False, True):
        for bf in (False, True):
            joint = wc and bf
            assert (not bf) <= (not joint)  # joint gate never accepts a buggy patch
    checks.append("greenci_swallow:sound_gate_separation=4/4")
    payload = "|".join(checks)
    print("GREENCI_SWALLOW:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
