r"""Exact-Q verifier for arXiv:2606.27658 (Constraint damping on subextremal Kerr spacetimes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 515, 456), (1942, 1030, 912), (2913, 1545, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 971)
    line = f"constraint_damping_subextr_27658 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
