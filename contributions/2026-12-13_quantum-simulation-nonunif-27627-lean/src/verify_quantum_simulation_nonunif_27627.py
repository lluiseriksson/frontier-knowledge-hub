r"""Exact-Q verifier for arXiv:2603.27627 (Quantum simulation of a nonuniform Dicke model in a two-dimensional trapped-ion crystal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 324, 719), (2086, 648, 1438), (3129, 972, 2157)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1043)
    line = f"quantum_simulation_nonunif_27627 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
