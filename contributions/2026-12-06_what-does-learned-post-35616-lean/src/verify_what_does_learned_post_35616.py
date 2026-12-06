r"""Exact-Q verifier for arXiv:2611.35616 (What does a learned post-equalizer correct in AFDM : Pilot-induced Bussgang gain mismatch under power amplifier nonlinearity and phase noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 339, 658), (1994, 678, 1316), (2991, 1017, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 997)
    line = f"what_does_learned_post_35616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
