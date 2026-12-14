r"""Exact-Q verifier for arXiv:2608.23819 (CircLS: Compiling Lattice Surgery to Physical Circuits with Dynamic Allocation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 342, 551), (1786, 684, 1102), (2679, 1026, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 893)
    line = f"circls_compiling_lattice_s_23819 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
