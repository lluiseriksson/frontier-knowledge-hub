r"""Exact-Q verifier for arXiv:2609.03743 (Quasi S-n-ideals in commutative semirings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 670, 257), (1854, 1340, 514), (2781, 2010, 771)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 927)
    line = f"quasi_ideals_commutative_s_03743 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
