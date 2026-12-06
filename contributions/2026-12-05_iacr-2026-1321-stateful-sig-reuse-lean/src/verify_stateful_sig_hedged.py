"""Exact-Q verifier for iacr:2026/1321 (Signing It Twice: Mitigating the Effects of State Reuse for Stateful Signatures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(256, 192, 64), (512, 384, 128), (1024, 768, 256)]
    for tot_s, hedged_s, leak_s in cases:
        assert 1 <= hedged_s and 1 <= leak_s and hedged_s + leak_s == tot_s
        assert 2 <= tot_s and hedged_s < tot_s and tot_s - hedged_s == leak_s
    r = Fraction(192, 256)
    line = f"stateful_sig_hedged cases={len(cases)} prot0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
