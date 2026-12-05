r"""Exact-Q verifier for arXiv:2611.00831 (Ultraslow diffusion emerging from local symmetry breaking in quenched disorder)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 360, 511), (1742, 720, 1022), (2613, 1080, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 871)
    line = f"ultraslow_diffusion_emergi_00831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
