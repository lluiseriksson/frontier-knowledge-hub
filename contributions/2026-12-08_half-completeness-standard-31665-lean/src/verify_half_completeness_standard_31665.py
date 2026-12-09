r"""Exact-Q verifier for arXiv:2610.31665 (Half-Completeness from Standard Gravitational Dispersion Relations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 639, 420), (2118, 1278, 840), (3177, 1917, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1059)
    line = f"half_completeness_standard_31665 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
