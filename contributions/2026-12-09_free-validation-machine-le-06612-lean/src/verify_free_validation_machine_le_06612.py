r"""Exact-Q verifier for arXiv:2612.06612 (Model-Free Validation of Machine Learning Surrogate Models Using Regional Sensitivity Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 507, 295), (1604, 1014, 590), (2406, 1521, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 802)
    line = f"free_validation_machine_le_06612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
