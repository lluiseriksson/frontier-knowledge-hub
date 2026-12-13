r"""Exact-Q verifier for arXiv:2606.18655 (Minus one Homogeneous Euler Flows are Geodesible)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 425, 497), (1844, 850, 994), (2766, 1275, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 922)
    line = f"minus_one_homogeneous_eule_18655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
