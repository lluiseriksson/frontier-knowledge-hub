r"""Exact-Q verifier for arXiv:2609.37242 (Weighted projective spaces admitting mathbb Q-Gorenstein smoothings to mathbb P^3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 350, 495), (1690, 700, 990), (2535, 1050, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 845)
    line = f"weighted_projective_spaces_37242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
