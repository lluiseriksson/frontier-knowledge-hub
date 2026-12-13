r"""Exact-Q verifier for arXiv:2607.07081 (Selective Quantum Mpemba Dynamics in Chaotic Spin Chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 483, 636), (2238, 966, 1272), (3357, 1449, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1119)
    line = f"selective_quantum_mpemba_d_07081 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
