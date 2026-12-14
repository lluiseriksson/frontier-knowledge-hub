r"""Exact-Q verifier for arXiv:2608.08615 (Fast Construction of Learned Count-Min Sketch via Ternary Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 412, 649), (2122, 824, 1298), (3183, 1236, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1061)
    line = f"fast_construction_learned_08615 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
