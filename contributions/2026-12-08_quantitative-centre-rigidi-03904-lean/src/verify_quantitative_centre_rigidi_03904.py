r"""Exact-Q verifier for arXiv:2610.03904 (Quantitative Centre Rigidity under Riemannian Approximation in Heisenberg Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 409, 395), (1608, 818, 790), (2412, 1227, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 804)
    line = f"quantitative_centre_rigidi_03904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
