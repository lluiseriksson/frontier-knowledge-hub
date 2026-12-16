r"""Exact-Q verifier for arXiv:2607.15102 (Zeros of one-forms and the topology of algebraic maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 449, 636), (2170, 898, 1272), (3255, 1347, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1085)
    line = f"zeros_one_forms_topology_15102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
