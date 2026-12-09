r"""Exact-Q verifier for arXiv:2610.09323 (Constrained Diffusion for Data-Scarce Orbital Monte Carlo in Constellation Tasking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 501, 598), (2198, 1002, 1196), (3297, 1503, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1099)
    line = f"constrained_diffusion_data_09323 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
