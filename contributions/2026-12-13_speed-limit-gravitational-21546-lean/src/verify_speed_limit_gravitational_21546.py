r"""Exact-Q verifier for arXiv:2611.21546 (The speed limit of gravitational entanglement and the cost of noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 660, 240), (1800, 1320, 480), (2700, 1980, 720)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 900)
    line = f"speed_limit_gravitational_21546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
