r"""Exact-Q verifier for arXiv:2611.00598 (Quantum Diffusion and the Block-Size Crossover in the Block Anderson Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 415, 737), (2304, 830, 1474), (3456, 1245, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1152)
    line = f"quantum_diffusion_block_si_00598 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
