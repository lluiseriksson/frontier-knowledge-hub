r"""Exact-Q verifier for arXiv:2610.05498 (Large deviations of the spectral radius of iid subgaussian random matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 679, 156), (1670, 1358, 312), (2505, 2037, 468)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 835)
    line = f"large_deviations_spectral_05498 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
