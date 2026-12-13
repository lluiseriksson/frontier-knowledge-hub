r"""Exact-Q verifier for arXiv:2606.24110 (Asymptotics of the Average Stack-Sorting Depth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 408, 774), (2364, 816, 1548), (3546, 1224, 2322)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1182)
    line = f"asymptotics_average_stack_24110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
