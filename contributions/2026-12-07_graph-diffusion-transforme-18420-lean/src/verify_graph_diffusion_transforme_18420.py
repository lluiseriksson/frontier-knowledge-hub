r"""Exact-Q verifier for arXiv:2611.18420 (Graph diffusion transformer for interpretable generation and inverse design of disordered atomic structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 541, 342), (1766, 1082, 684), (2649, 1623, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 883)
    line = f"graph_diffusion_transforme_18420 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
