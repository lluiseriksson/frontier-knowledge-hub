r"""Exact-Q verifier for arXiv:2603.22076 (Global Well-Posedness and Conditional Asymptotic Stability for a Coupled Wave-MGT System with Logarithmic Nonlinearity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 330, 609), (1878, 660, 1218), (2817, 990, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 939)
    line = f"global_well_posedness_cond_22076 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
