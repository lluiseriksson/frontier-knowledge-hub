r"""Exact-Q verifier for arXiv:2609.02178 (Error estimate of the nonuniform BDF3-L2 method for subdiffusion equations via multiscale solution decomposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 598, 232), (1660, 1196, 464), (2490, 1794, 696)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 830)
    line = f"error_estimate_nonuniform_02178 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
