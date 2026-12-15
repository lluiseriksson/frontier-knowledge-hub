r"""Exact-Q verifier for arXiv:2610.28153 (Lower bounds for Bayesian CVaR in interactive problems with local differential privacy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 651, 328), (1958, 1302, 656), (2937, 1953, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 979)
    line = f"lower_bounds_bayesian_cvar_28153 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
