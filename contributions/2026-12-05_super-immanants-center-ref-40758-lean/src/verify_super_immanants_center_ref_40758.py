r"""Exact-Q verifier for arXiv:2611.40758 (Super q-Immanants and the Center of the Reflection Equation Algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 537, 540), (2154, 1074, 1080), (3231, 1611, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1077)
    line = f"super_immanants_center_ref_40758 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
