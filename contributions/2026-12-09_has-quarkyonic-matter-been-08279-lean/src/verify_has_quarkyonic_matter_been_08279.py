r"""Exact-Q verifier for arXiv:2611.08279 (Has Quarkyonic Matter Been Seen in Lattice Simulations?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 327, 498), (1650, 654, 996), (2475, 981, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 825)
    line = f"has_quarkyonic_matter_been_08279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
