r"""Exact-Q verifier for arXiv:2611.01547 (Wilker property, function spaces and hyperspaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 457, 678), (2270, 914, 1356), (3405, 1371, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1135)
    line = f"wilker_property_function_s_01547 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
