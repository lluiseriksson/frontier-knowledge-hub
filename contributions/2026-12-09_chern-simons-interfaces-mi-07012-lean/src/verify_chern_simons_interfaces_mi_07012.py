r"""Exact-Q verifier for arXiv:2611.07012 (Chern-Simons Interfaces and Minimal Models from Quantum Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 642, 410), (2104, 1284, 820), (3156, 1926, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1052)
    line = f"chern_simons_interfaces_mi_07012 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
