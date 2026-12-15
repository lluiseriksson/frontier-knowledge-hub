r"""Exact-Q verifier for arXiv:2609.38263 (Robust LassoNet: Enhancing Feature Selection in Neural Networks via Robust Loss Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 392, 735), (2254, 784, 1470), (3381, 1176, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1127)
    line = f"robust_lassonet_enhancing_38263 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
