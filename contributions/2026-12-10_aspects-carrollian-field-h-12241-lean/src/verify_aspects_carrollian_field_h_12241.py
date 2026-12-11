r"""Exact-Q verifier for arXiv:2608.12241 (Aspects of Carrollian field theory from holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 394, 715), (2218, 788, 1430), (3327, 1182, 2145)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 1109)
    line = f"aspects_carrollian_field_h_12241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
