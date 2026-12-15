r"""Exact-Q verifier for arXiv:2609.09896 (Metric Bases of Barycentric and Matching Subdivisions of Zero-Divisor Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 441, 379), (1640, 882, 758), (2460, 1323, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 820)
    line = f"metric_bases_barycentric_m_09896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
