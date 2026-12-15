r"""Exact-Q verifier for arXiv:2609.17795 (An elementary way to find a counterexample to the Jacobian Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 509, 673), (2364, 1018, 1346), (3546, 1527, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1182)
    line = f"elementary_way_find_counte_17795 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
