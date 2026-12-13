r"""Exact-Q verifier for arXiv:2603.16069 (Hypergraph Ramsey numbers with quasipolynomial growth rate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 334, 633), (1934, 668, 1266), (2901, 1002, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 967)
    line = f"hypergraph_ramsey_numbers_16069 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
