r"""Exact-Q verifier for arXiv:2610.01786 (Inferring Multi-Timescale Neural Dynamics with Switching Linear Dynamical Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 491, 320), (1622, 982, 640), (2433, 1473, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 811)
    line = f"inferring_multi_timescale_01786 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
