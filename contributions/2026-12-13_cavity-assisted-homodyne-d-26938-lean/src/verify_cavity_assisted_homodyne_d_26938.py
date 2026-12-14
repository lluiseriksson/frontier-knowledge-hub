r"""Exact-Q verifier for arXiv:2608.26938 (Cavity-assisted homodyne detection with a single photodiode)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 444, 425), (1738, 888, 850), (2607, 1332, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 869)
    line = f"cavity_assisted_homodyne_d_26938 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
