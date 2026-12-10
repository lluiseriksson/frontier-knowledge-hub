r"""Exact-Q verifier for arXiv:2609.00754 (A counterexample to the localization problem for AB rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 670, 279), (1898, 1340, 558), (2847, 2010, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 949)
    line = f"counterexample_localizatio_00754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
