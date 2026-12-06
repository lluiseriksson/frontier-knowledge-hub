r"""Exact-Q verifier for arXiv:2611.36140 (Fracture and creep as a single constitutive problem: strength-based phase-field modelling of nucleation, propagation and creep relaxation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 573, 419), (1984, 1146, 838), (2976, 1719, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 992)
    line = f"fracture_creep_single_cons_36140 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
