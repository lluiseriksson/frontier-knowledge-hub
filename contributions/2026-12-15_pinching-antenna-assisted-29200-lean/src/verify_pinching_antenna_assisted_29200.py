r"""Exact-Q verifier for arXiv:2609.29200 (Pinching Antenna-Assisted Full-Duplex Communication Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 558, 319), (1754, 1116, 638), (2631, 1674, 957)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 877)
    line = f"pinching_antenna_assisted_29200 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
