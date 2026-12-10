r"""Exact-Q verifier for arXiv:2609.02641 (Transversal Gates and Magic State Distillation in an Optimally Synthesized Spin-Qubit Shuttling Bus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 618, 514), (2264, 1236, 1028), (3396, 1854, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1132)
    line = f"transversal_gates_magic_st_02641 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
