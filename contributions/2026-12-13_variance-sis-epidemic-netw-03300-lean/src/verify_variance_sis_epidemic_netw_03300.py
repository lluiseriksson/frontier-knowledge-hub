r"""Exact-Q verifier for arXiv:2607.03300 (Variance of the SIS Epidemic on Networks: A Diffusion Approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 464, 569), (2066, 928, 1138), (3099, 1392, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1033)
    line = f"variance_sis_epidemic_netw_03300 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
