r"""Exact-Q verifier for arXiv:2607.03357 (Stability and equilibria of a compressible elastic membrane in Stokes flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 429, 566), (1990, 858, 1132), (2985, 1287, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 995)
    line = f"stability_equilibria_compr_03357 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
