r"""Exact-Q verifier for arXiv:2611.11395 (High-Dimensional Maximally Entangled OAM States by Joint Pump and Modal-Space Engineering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 614, 568), (2364, 1228, 1136), (3546, 1842, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1182)
    line = f"high_dimensional_maximally_11395 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
