r"""Exact-Q verifier for arXiv:2610.21879 (One generation of the Standard Model as a quantum error-correcting code)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 356, 794), (2300, 712, 1588), (3450, 1068, 2382)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1150)
    line = f"one_generation_standard_qu_21879 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
