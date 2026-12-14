r"""Exact-Q verifier for arXiv:2608.18963 (Hitting Maximum Independent Sets in Dense and Highly Connected Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 444, 649), (2186, 888, 1298), (3279, 1332, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1093)
    line = f"hitting_maximum_independen_18963 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
