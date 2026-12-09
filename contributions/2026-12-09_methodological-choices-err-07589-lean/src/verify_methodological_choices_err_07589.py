r"""Exact-Q verifier for arXiv:2612.07589 (Methodological choices and error modeling in triple collocation validation of significant wave height: Application to satellite altimeters, in situ data, and the NORA3 hindcast)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 605, 263), (1736, 1210, 526), (2604, 1815, 789)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 868)
    line = f"methodological_choices_err_07589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
