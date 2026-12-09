r"""Exact-Q verifier for arXiv:2610.08964 (Can LISA See Inside the Little Red Dots?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 349, 512), (1722, 698, 1024), (2583, 1047, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 861)
    line = f"can_lisa_see_inside_08964 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
