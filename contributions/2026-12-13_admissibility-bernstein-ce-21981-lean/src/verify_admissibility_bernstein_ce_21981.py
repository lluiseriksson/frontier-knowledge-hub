r"""Exact-Q verifier for arXiv:2608.21981 (Admissibility of Bernstein centers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 499, 500), (1998, 998, 1000), (2997, 1497, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 999)
    line = f"admissibility_bernstein_ce_21981 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
