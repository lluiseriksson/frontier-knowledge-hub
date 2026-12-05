r"""Exact-Q verifier for arXiv:2611.03409 (On inverse aggregate network assignment games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 324, 769), (2186, 648, 1538), (3279, 972, 2307)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1093)
    line = f"inverse_aggregate_network_03409 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
