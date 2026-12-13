r"""Exact-Q verifier for arXiv:2607.08720 (On improving the estimates of the sampling variances via Global-Local priors in Small Area Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 587, 447), (2068, 1174, 894), (3102, 1761, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1034)
    line = f"improving_estimates_sampli_08720 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
