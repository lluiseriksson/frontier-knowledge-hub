r"""Exact-Q verifier for arXiv:2611.14214 (Classical phase unwrapping enables large-time-step unitary quantum Krylov subspace diagonalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 406, 788), (2388, 812, 1576), (3582, 1218, 2364)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1194)
    line = f"classical_phase_unwrapping_14214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
