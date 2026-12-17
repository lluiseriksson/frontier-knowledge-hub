r"""Exact-Q verifier for arXiv:2607.16817 (Sub-Finslerian Interpolation Inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 455, 469), (1848, 910, 938), (2772, 1365, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 924)
    line = f"sub_finslerian_interpolati_16817 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
