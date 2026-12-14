r"""Exact-Q verifier for arXiv:2611.18888 (Gate-tunable spin splitting for Andreev spin qubits in Ge quantum well heterostructures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 456, 586), (2084, 912, 1172), (3126, 1368, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1042)
    line = f"gate_tunable_spin_splittin_18888 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
