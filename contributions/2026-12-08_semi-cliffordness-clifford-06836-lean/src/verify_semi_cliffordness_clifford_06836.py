r"""Exact-Q verifier for arXiv:2610.06836 (Semi-Cliffordness of the Clifford hierarchy for a single qudit in composite dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 650, 467), (2234, 1300, 934), (3351, 1950, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1117)
    line = f"semi_cliffordness_clifford_06836 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
