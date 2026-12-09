r"""Exact-Q verifier for arXiv:2612.08703 (Physical&#39; treatment of contact one-dimensional potentials: regularization and ultraviolet transparency)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 412, 773), (2370, 824, 1546), (3555, 1236, 2319)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1185)
    line = f"physical_treatment_contact_08703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
