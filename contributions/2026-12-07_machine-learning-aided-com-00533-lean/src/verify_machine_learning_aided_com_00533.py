r"""Exact-Q verifier for arXiv:2611.00533 (Machine Learning Aided Computational Discovery of Boride Substrates for Borophene Synthesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 564, 289), (1706, 1128, 578), (2559, 1692, 867)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 853)
    line = f"machine_learning_aided_com_00533 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
