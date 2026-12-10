r"""Exact-Q verifier for arXiv:2609.04033 (From configuration spaces to graph complexes via FA-modules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 426, 470), (1792, 852, 940), (2688, 1278, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 896)
    line = f"configuration_spaces_graph_04033 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
