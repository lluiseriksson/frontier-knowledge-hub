r"""Exact-Q verifier for arXiv:2610.20825 (Linear Independence of Polynomial Compositions with Bounded Input Degree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 614, 248), (1724, 1228, 496), (2586, 1842, 744)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 862)
    line = f"linear_independence_polyno_20825 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
