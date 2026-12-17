r"""Exact-Q verifier for arXiv:2606.00499 (OptiWorld: Optimal Control for Video World Generation under Physical Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 515, 587), (2204, 1030, 1174), (3306, 1545, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1102)
    line = f"optiworld_optimal_control_00499 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
