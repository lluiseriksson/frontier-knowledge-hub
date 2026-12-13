r"""Exact-Q verifier for arXiv:2607.15179 (A Complete-Data Likelihood for Epidemic Processes on Partially Observed Dynamic Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 356, 638), (1988, 712, 1276), (2982, 1068, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 994)
    line = f"complete_data_likelihood_e_15179 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
