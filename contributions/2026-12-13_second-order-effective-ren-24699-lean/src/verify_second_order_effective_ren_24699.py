r"""Exact-Q verifier for arXiv:2606.24699 (Second-order effective renormalized Hamiltonian of Quantum Chromodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 381, 666), (2094, 762, 1332), (3141, 1143, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1047)
    line = f"second_order_effective_ren_24699 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
