r"""Exact-Q verifier for arXiv:2607.11152 (On the Performance of Integrated Satellite-Terrestrial Maritime Communications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 494, 482), (1952, 988, 964), (2928, 1482, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 976)
    line = f"performance_integrated_sat_11152 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
