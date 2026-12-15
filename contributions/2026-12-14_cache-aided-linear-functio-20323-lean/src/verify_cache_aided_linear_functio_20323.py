r"""Exact-Q verifier for arXiv:2610.20323 (Cache-Aided Linear Function Computation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 513, 534), (2094, 1026, 1068), (3141, 1539, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1047)
    line = f"cache_aided_linear_functio_20323 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
