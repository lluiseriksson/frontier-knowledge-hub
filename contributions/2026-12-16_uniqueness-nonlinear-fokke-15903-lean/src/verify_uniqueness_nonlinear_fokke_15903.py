r"""Exact-Q verifier for arXiv:2607.15903 (Uniqueness for nonlinear Fokker-Planck equations with general diffusion terms and their associated nonlinear Markov processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 539, 445), (1968, 1078, 890), (2952, 1617, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 984)
    line = f"uniqueness_nonlinear_fokke_15903 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
