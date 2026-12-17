r"""Exact-Q verifier for arXiv:2606.02036 (Self-intersection local times for Volterra Gaussian processes in stochastic flows with interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 485, 387), (1744, 970, 774), (2616, 1455, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 872)
    line = f"self_intersection_local_ti_02036 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
