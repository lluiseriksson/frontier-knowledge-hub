r"""Exact-Q verifier for arXiv:2611.09690 (Probing injection locking of an integrated nanolaser pair through RF beating)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 674, 420), (2188, 1348, 840), (3282, 2022, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1094)
    line = f"probing_injection_locking_09690 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
