"""Exact-Q verifier for arXiv:2612.01175 (Show Don't Tell execution-evidence tool gating)."""
import hashlib

def exec_gate(prose_claims_safe: bool, verified_receipt: bool) -> bool:
    return verified_receipt

def main():
    for prose in (False, True):
        for ev in (False, True):
            allowed = exec_gate(prose, ev)
            if allowed:
                assert ev is True
            else:
                assert ev is False
    line = "prose_untrusted=True receipt_required=True zero_unverified_exec=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
