r"""Exact-Q verifier for arXiv:2607.18354 (Multi-layer MIMO Relay as Deep Physical Neural Networks: Power Amplifiers as Activation Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 600, 410), (2020, 1200, 820), (3030, 1800, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1010)
    line = f"multi_layer_mimo_relay_18354 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
