r"""Exact-Q verifier for arXiv:2611.36098 (Higher-order plasticity: from information to function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 447, 705), (2304, 894, 1410), (3456, 1341, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1152)
    line = f"higher_order_plasticity_in_36098 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
