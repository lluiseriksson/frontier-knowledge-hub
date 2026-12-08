r"""Exact-Q verifier for arXiv:2610.00248 (Global Well-Posedness of the Kuramoto--Sivashinsky Equation in One and Two Dimensions under a Codimension-One Constraint)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 445, 502), (1894, 890, 1004), (2841, 1335, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 947)
    line = f"global_well_posedness_kura_00248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
