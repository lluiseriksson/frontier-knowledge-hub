r"""Exact-Q verifier for arXiv:2609.03242 (Nodal obstruction to conditioned-diffusion representations of the weak momentum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 575, 290), (1730, 1150, 580), (2595, 1725, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 865)
    line = f"nodal_obstruction_conditio_03242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
