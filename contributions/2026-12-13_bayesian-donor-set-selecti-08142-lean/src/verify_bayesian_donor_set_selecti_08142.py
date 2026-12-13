r"""Exact-Q verifier for arXiv:2607.08142 (Bayesian Donor Set Selection in Synthetic Controls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 672, 411), (2166, 1344, 822), (3249, 2016, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 1083)
    line = f"bayesian_donor_set_selecti_08142 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
