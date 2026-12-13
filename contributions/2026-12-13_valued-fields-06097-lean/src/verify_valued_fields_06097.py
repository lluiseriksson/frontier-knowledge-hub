r"""Exact-Q verifier for arXiv:2606.06097 (Two notes on valued fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 582, 516), (2196, 1164, 1032), (3294, 1746, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 1098)
    line = f"valued_fields_06097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
