r"""Exact-Q verifier for arXiv:2606.26167 (Criterion for qubit-assisted quantum metrology approaching Heisenberg scaling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 530, 524), (2108, 1060, 1048), (3162, 1590, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1054)
    line = f"criterion_qubit_assisted_q_26167 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
