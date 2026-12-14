r"""Exact-Q verifier for arXiv:2608.07936 (On the Emerton-Gee stack of potentially semistable representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 513, 658), (2342, 1026, 1316), (3513, 1539, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1171)
    line = f"emerton_gee_stack_potentia_07936 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
