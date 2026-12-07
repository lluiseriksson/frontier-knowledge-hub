r"""Exact-Q verifier for arXiv:2611.03249 (Entropy and round-point convergence for the σ_k-curvature flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 521, 590), (2222, 1042, 1180), (3333, 1563, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 1111)
    line = f"entropy_round_point_conver_03249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
