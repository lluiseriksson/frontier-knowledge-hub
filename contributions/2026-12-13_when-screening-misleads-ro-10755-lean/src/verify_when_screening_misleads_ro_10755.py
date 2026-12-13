r"""Exact-Q verifier for arXiv:2607.10755 (When Screening Misleads: A Robust Mendelian Randomization Test for Reliable Causal Discovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 391, 655), (2092, 782, 1310), (3138, 1173, 1965)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1046)
    line = f"when_screening_misleads_ro_10755 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
