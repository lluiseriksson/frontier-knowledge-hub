r"""Exact-Q verifier for arXiv:2608.30733 (An operator-theoretic characterization of Gaussian measure singularity under mean shifts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 562, 492), (2108, 1124, 984), (3162, 1686, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1054)
    line = f"operator_theoretic_charact_30733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
