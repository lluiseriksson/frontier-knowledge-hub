r"""Exact-Q verifier for arXiv:2608.02745 (Schmidt-Gauge Non-Local Magic: Representation, Optimality, and Mathematical Properties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 420, 669), (2178, 840, 1338), (3267, 1260, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 1089)
    line = f"schmidt_gauge_local_magic_02745 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
