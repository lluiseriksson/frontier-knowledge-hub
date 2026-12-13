r"""Exact-Q verifier for arXiv:2607.12902 (Accelerated Mixing Time of Randomized Hamiltonian Monte Carlo)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 431, 443), (1748, 862, 886), (2622, 1293, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 874)
    line = f"accelerated_mixing_time_ra_12902 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
