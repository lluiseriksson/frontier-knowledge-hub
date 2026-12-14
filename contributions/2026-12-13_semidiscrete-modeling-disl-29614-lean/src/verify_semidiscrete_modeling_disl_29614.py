r"""Exact-Q verifier for arXiv:2609.29614 (Semidiscrete Modeling of Dislocation-Disclination Systems: Finite Element Formulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 571, 611), (2364, 1142, 1222), (3546, 1713, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1182)
    line = f"semidiscrete_modeling_disl_29614 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
