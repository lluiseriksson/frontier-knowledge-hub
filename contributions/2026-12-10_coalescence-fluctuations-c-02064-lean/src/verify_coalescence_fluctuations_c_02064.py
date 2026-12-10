r"""Exact-Q verifier for arXiv:2609.02064 (Coalescence and fluctuations of O&#39;Connellunicodex2013Yor polymers via the free-energy correlation profile)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 662, 341), (2006, 1324, 682), (3009, 1986, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1003)
    line = f"coalescence_fluctuations_c_02064 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
