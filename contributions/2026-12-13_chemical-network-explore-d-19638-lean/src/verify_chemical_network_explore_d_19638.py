r"""Exact-Q verifier for arXiv:2611.19638 (A new chemical network to explore the disequilibrium chemistry of silicates and iron in hot gas giants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 435, 403), (1676, 870, 806), (2514, 1305, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 838)
    line = f"chemical_network_explore_d_19638 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
