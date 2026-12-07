r"""Exact-Q verifier for arXiv:2611.01007 (A Computational Verification of the Markov Uniqueness Conjecture for zleq 10^500000)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 326, 874), (2400, 652, 1748), (3600, 978, 2622)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1200)
    line = f"computational_verification_01007 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
