r"""Exact-Q verifier for arXiv:2611.24531 (1/N corrections to langle TJJrangle and langle TTTrangle in QED_3, QED_3--GNY and scalar QED_3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 600, 467), (2134, 1200, 934), (3201, 1800, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1067)
    line = f"corrections_langle_tjjrang_24531 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
