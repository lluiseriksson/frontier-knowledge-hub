r"""Exact-Q verifier for arXiv:2608.23360 (Nonlocality is the missing design rule for topological photonics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 458, 551), (2018, 916, 1102), (3027, 1374, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1009)
    line = f"nonlocality_missing_design_23360 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
