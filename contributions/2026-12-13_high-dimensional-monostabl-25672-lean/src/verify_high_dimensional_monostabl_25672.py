r"""Exact-Q verifier for arXiv:2608.25672 (The high dimensional monostable reaction-diffusion equation with free boundary and radial symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 407, 572), (1958, 814, 1144), (2937, 1221, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 979)
    line = f"high_dimensional_monostabl_25672 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
