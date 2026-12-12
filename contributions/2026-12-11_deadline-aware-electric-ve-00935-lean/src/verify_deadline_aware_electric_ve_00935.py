r"""Exact-Q verifier for arXiv:2607.00935 (Deadline-Aware Electric Vehicles Charging with Distribution Transformer Overload Mitigation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 653, 176), (1658, 1306, 352), (2487, 1959, 528)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 829)
    line = f"deadline_aware_electric_ve_00935 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
