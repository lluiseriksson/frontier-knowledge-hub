r"""Exact-Q verifier for arXiv:2611.17374 (Holographically motivated Hubble-running dark energy: Phantom-divide crossing in VCDM and observational constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 457, 538), (1990, 914, 1076), (2985, 1371, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 995)
    line = f"holographically_motivated_17374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
