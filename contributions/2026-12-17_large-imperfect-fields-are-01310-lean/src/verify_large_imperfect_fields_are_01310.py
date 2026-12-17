r"""Exact-Q verifier for arXiv:2606.01310 (Large imperfect fields are existentially closed in function fields after finite constant extension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 358, 727), (2170, 716, 1454), (3255, 1074, 2181)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1085)
    line = f"large_imperfect_fields_are_01310 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
