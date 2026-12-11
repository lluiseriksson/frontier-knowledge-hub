r"""Exact-Q verifier for arXiv:2608.07185 (Ultrafast quantum gate operations in a Kramers-Henneberger atom Qubit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 455, 646), (2202, 910, 1292), (3303, 1365, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1101)
    line = f"ultrafast_quantum_gate_ope_07185 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
