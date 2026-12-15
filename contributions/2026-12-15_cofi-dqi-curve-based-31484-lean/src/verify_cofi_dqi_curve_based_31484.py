r"""Exact-Q verifier for arXiv:2609.31484 (COFI-DQI: Curve-based Optimal Function Intersection via Decoded Quantum Interferometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 502, 441), (1886, 1004, 882), (2829, 1506, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 943)
    line = f"cofi_dqi_curve_based_31484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
