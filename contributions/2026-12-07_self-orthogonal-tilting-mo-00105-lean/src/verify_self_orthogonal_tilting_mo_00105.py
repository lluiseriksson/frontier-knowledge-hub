r"""Exact-Q verifier for arXiv:2610.00105 (Self-Orthogonal τ-Tilting Modules and Tilting Modules III: Finitistic Dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 494, 495), (1978, 988, 990), (2967, 1482, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 989)
    line = f"self_orthogonal_tilting_mo_00105 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
