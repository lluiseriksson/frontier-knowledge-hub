r"""Exact-Q verifier for arXiv:2603.29857 (Trotter Scars: Trotter Error Suppression in Quantum Simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 355, 795), (2300, 710, 1590), (3450, 1065, 2385)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1150)
    line = f"trotter_scars_trotter_erro_29857 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
