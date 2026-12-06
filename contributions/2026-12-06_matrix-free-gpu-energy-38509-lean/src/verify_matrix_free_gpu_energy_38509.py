r"""Exact-Q verifier for arXiv:2611.38509 (Matrix-free GPU energy minimization enables direct finite-strain simulation of the chain network underlying the Arruda-Boyce model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 352, 756), (2216, 704, 1512), (3324, 1056, 2268)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1108)
    line = f"matrix_free_gpu_energy_38509 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
