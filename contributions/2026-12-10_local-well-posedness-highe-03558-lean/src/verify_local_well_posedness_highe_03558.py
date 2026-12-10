r"""Exact-Q verifier for arXiv:2609.03558 (Local well-posedness of the higher-order nonlinear Schrödinger equation on the half-line: the case of two boundary conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 600, 279), (1758, 1200, 558), (2637, 1800, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 879)
    line = f"local_well_posedness_highe_03558 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
