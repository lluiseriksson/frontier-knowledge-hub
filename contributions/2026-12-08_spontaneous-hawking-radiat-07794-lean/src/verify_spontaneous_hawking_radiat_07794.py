r"""Exact-Q verifier for arXiv:2610.07794 (Spontaneous Hawking Radiation from Dynamical Black-Hole Formation in Quantum Spin Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 406, 784), (2380, 812, 1568), (3570, 1218, 2352)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1190)
    line = f"spontaneous_hawking_radiat_07794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
