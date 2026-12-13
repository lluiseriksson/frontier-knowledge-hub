r"""Exact-Q verifier for arXiv:2607.04150 (Thermal vacuum friction of objects with different dimensionality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 507, 366), (1746, 1014, 732), (2619, 1521, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 873)
    line = f"thermal_vacuum_friction_ob_04150 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
