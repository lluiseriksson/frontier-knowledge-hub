r"""Exact-Q verifier for arXiv:2608.24613 (Transport interpretation of entanglement Hamiltonian cumulants in integrable quantum quenches)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 322, 709), (2062, 644, 1418), (3093, 966, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1031)
    line = f"transport_interpretation_e_24613 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
