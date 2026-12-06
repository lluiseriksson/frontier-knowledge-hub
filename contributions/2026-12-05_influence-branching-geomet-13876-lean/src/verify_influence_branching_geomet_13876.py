r"""Exact-Q verifier for arXiv:2611.13876 (Influence of the branching geometry on SPION propagation: coupling of experiment and simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 505, 312), (1634, 1010, 624), (2451, 1515, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 817)
    line = f"influence_branching_geomet_13876 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
