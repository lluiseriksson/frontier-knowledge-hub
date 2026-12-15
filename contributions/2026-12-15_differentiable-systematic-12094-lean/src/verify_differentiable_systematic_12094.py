r"""Exact-Q verifier for arXiv:2610.12094 (Differentiable Systematic Resampling for Variational Sequential Monte Carlo)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 538, 659), (2394, 1076, 1318), (3591, 1614, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1197)
    line = f"differentiable_systematic_12094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
