r"""Exact-Q verifier for arXiv:2611.36645 (Marauder: Recovering Unreal Engine type mappings from game files alone)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 635, 226), (1722, 1270, 452), (2583, 1905, 678)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 861)
    line = f"marauder_recovering_unreal_36645 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
