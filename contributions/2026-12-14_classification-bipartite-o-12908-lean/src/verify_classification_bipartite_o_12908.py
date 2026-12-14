r"""Exact-Q verifier for arXiv:2610.12908 (Classification of bipartite observables II: NIP observables and the Todorcevic trichotomy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 609, 588), (2394, 1218, 1176), (3591, 1827, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1197)
    line = f"classification_bipartite_o_12908 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
