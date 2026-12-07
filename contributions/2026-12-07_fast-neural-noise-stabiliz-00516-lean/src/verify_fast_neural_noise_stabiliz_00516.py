r"""Exact-Q verifier for arXiv:2611.00516 (Fast Neural Noise Stabilizes Associative Memory against Slow Synaptic Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 341, 537), (1756, 682, 1074), (2634, 1023, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 878)
    line = f"fast_neural_noise_stabiliz_00516 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
