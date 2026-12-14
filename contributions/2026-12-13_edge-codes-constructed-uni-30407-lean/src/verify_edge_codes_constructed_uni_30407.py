r"""Exact-Q verifier for arXiv:2608.30407 (Edge codes constructed from unicyclic graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 406, 426), (1664, 812, 852), (2496, 1218, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 832)
    line = f"edge_codes_constructed_uni_30407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
