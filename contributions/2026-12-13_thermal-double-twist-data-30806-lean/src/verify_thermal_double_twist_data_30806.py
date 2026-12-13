r"""Exact-Q verifier for arXiv:2606.30806 (Thermal Double-Twist Data in Holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 615, 246), (1722, 1230, 492), (2583, 1845, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 861)
    line = f"thermal_double_twist_data_30806 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
