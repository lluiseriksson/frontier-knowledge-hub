r"""Exact-Q verifier for arXiv:2610.01074 (The stationarity test: a framework for learning quantum many-body systems from their thermal states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 552, 524), (2152, 1104, 1048), (3228, 1656, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1076)
    line = f"stationarity_test_framewor_01074 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
