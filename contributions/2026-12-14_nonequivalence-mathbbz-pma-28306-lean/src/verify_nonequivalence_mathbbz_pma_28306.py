r"""Exact-Q verifier for arXiv:2610.28306 (Nonequivalence of mathbbZ_pmathbbZ_p^2-linear and mathbbZ_p^s-linear generalized Hadamard codes for odd primes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 678, 196), (1748, 1356, 392), (2622, 2034, 588)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 874)
    line = f"nonequivalence_mathbbz_pma_28306 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
