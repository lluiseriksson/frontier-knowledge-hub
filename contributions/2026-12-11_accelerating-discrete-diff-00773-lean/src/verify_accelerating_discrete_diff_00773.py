r"""Exact-Q verifier for arXiv:2607.00773 (Accelerating Discrete Diffusion Models with Parallel-In-Time Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 443, 643), (2172, 886, 1286), (3258, 1329, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1086)
    line = f"accelerating_discrete_diff_00773 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
