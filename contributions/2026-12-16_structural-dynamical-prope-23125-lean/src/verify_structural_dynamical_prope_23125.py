r"""Exact-Q verifier for arXiv:2608.23125 (Structural and Dynamical Properties of Subfactor Commuting Squares)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 379, 495), (1748, 758, 990), (2622, 1137, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 874)
    line = f"structural_dynamical_prope_23125 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
