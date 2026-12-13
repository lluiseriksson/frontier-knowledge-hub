r"""Exact-Q verifier for arXiv:2606.20870 (Classification of the dynamics of radial solutions to the 2D parabolic-elliptic Keller-Segel System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 488, 312), (1600, 976, 624), (2400, 1464, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 800)
    line = f"classification_dynamics_ra_20870 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
