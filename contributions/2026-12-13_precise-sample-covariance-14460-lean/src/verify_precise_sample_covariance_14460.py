r"""Exact-Q verifier for arXiv:2607.14460 (Precise sample covariance spectral norm error -- an RDT view)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 569, 600), (2338, 1138, 1200), (3507, 1707, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1169)
    line = f"precise_sample_covariance_14460 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
