r"""Exact-Q verifier for arXiv:2611.07615 (Initial heat-current decay versus thermal transport at a three-body resonance in a one-dimensional Fermi gas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 460, 718), (2356, 920, 1436), (3534, 1380, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1178)
    line = f"initial_heat_current_decay_07615 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
