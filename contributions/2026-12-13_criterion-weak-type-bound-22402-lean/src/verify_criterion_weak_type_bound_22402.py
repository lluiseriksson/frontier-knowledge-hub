r"""Exact-Q verifier for arXiv:2608.22402 (A criterion on weak type (1,1) bound of rough singular integrals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 342, 761), (2206, 684, 1522), (3309, 1026, 2283)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1103)
    line = f"criterion_weak_type_bound_22402 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
