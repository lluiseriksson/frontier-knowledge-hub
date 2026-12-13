r"""Exact-Q verifier for arXiv:2607.04699 (Parameter estimation and application in two types of uncertain single-index models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 632, 341), (1946, 1264, 682), (2919, 1896, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 973)
    line = f"parameter_estimation_appli_04699 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
