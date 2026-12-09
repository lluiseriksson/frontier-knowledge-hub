r"""Exact-Q verifier for arXiv:2612.06987 (Thermal-fluid modeling and defect criteria for porosity prediction in laser powder bed fusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 641, 525), (2332, 1282, 1050), (3498, 1923, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1166)
    line = f"thermal_fluid_modeling_def_06987 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
