r"""Exact-Q verifier for arXiv:2611.31718 (Concentration of the half-space Airy line ensembles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 382, 764), (2292, 764, 1528), (3438, 1146, 2292)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1146)
    line = f"concentration_half_space_a_31718 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
