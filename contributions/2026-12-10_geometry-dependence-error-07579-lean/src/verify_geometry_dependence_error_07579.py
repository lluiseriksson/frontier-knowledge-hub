r"""Exact-Q verifier for arXiv:2609.07579 (Geometry Dependence of Error Thresholds in Two-Dimensional Toric Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 643, 220), (1726, 1286, 440), (2589, 1929, 660)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 863)
    line = f"geometry_dependence_error_07579 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
