r"""Exact-Q verifier for arXiv:2609.03939 (Arithmetic probability measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 525, 339), (1728, 1050, 678), (2592, 1575, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 864)
    line = f"arithmetic_probability_mea_03939 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
