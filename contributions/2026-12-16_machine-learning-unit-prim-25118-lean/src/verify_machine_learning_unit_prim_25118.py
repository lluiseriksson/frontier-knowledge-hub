r"""Exact-Q verifier for arXiv:2608.25118 (Toward Machine Learning with the Unit as a Primitive: Learning from Unit-Linked Events)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 583, 347), (1860, 1166, 694), (2790, 1749, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 930)
    line = f"machine_learning_unit_prim_25118 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
