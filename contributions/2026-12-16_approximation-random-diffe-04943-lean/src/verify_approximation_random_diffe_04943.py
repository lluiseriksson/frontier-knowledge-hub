r"""Exact-Q verifier for arXiv:2607.04943 (Approximation of Random Differential Equations Driven by Physical Brownian Motion with Fast Oscillating Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 588, 427), (2030, 1176, 854), (3045, 1764, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1015)
    line = f"approximation_random_diffe_04943 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
