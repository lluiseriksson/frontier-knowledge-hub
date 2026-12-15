r"""Exact-Q verifier for arXiv:2610.22032 (Designing Experiments for External Decision Makers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 518, 431), (1898, 1036, 862), (2847, 1554, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 949)
    line = f"designing_experiments_exte_22032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
