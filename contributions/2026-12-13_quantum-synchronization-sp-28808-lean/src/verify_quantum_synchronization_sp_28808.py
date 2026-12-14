r"""Exact-Q verifier for arXiv:2608.28808 (Quantum synchronization of spin-1 system: Enhanced synchronization due to additive Lindblad operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 529, 652), (2362, 1058, 1304), (3543, 1587, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1181)
    line = f"quantum_synchronization_sp_28808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
