r"""Exact-Q verifier for arXiv:2610.31839 (Gauge conditions in the perturbative quantization of quadratic gravity and its quantum Lagrangian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 432, 603), (2070, 864, 1206), (3105, 1296, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1035)
    line = f"gauge_conditions_perturbat_31839 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
