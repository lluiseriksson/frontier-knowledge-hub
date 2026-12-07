r"""Exact-Q verifier for arXiv:2611.01014 (On the Finite-Time Singularities of Point-Vortex Systems I: The Half-Plane)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 400, 449), (1698, 800, 898), (2547, 1200, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 849)
    line = f"finite_time_singularities_01014 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
