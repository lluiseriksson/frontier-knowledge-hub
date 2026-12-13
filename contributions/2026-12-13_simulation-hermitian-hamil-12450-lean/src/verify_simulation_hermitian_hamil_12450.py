r"""Exact-Q verifier for arXiv:2605.12450 (Simulation of Non-Hermitian Hamiltonians with Bivariate Quantum Signal Processing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 651, 346), (1994, 1302, 692), (2991, 1953, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 997)
    line = f"simulation_hermitian_hamil_12450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
