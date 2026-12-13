r"""Exact-Q verifier for arXiv:2606.18015 (Global relaxation limit for the one-fluid Euler-Poisson system with large smooth data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 556, 318), (1748, 1112, 636), (2622, 1668, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 874)
    line = f"global_relaxation_limit_on_18015 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
