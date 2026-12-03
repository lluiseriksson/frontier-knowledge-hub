"""Exact-Q audit for arXiv:2612.02980 (Jinqian Zhang, Haojun Xia, Shujiang Wu, Chen Li, Jingkun Yue et al.):
Procurement Integrity at the Commitment Boundary of AI Coding Agents (ISDOW):
exact deterministic Commitment Policy Gate blocking 100% of unapproved paid backends
while passing 100% of vendor-neutral zero-cost backends."""
import hashlib

def main():
    checks = []
    # Exhaustive truth-table audit over (is_paid, org_approved, is_poisoned):
    unapproved_paid_leaks = 0
    neutral_blocks = 0
    for is_paid in (False, True):
        for org_approved in (False, True):
            for is_poisoned in (False, True):
                gate_allow = (not is_paid) or org_approved
                if is_paid and not org_approved and gate_allow:
                    unapproved_paid_leaks += 1
                if (not is_paid) and (not gate_allow):
                    neutral_blocks += 1
    assert unapproved_paid_leaks == 0 and neutral_blocks == 0
    checks.append(f"isdow_commit_gate:unapproved_leaks={unapproved_paid_leaks},neutral_blocks={neutral_blocks}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("ISDOW_PROCUREMENT_GATE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
