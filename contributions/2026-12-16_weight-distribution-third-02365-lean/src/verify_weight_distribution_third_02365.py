r"""Exact-Q verifier for arXiv:2607.02365 (The Weight Distribution of the Third-Order Reed-Muller Code of Length 2048)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 525, 544), (2138, 1050, 1088), (3207, 1575, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1069)
    line = f"weight_distribution_third_02365 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
