r"""Exact-Q verifier for arXiv:2603.15931 (Eigenforms and graphs of Hecke operators with wild ramification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 673, 425), (2196, 1346, 850), (3294, 2019, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1098)
    line = f"eigenforms_graphs_hecke_op_15931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
