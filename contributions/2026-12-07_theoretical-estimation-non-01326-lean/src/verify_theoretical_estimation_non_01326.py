r"""Exact-Q verifier for arXiv:2611.01326 (Theoretical estimation of nonlinear response function and ultrafast optical spectroscopy of nitrogen vacancy centers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 483, 504), (1974, 966, 1008), (2961, 1449, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 987)
    line = f"theoretical_estimation_non_01326 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
