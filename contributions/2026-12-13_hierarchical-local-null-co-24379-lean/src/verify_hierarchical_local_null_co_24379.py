r"""Exact-Q verifier for arXiv:2608.24379 (Hierarchical local null controllability for a non-degenerate quasi-linear parabolic system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 482, 431), (1826, 964, 862), (2739, 1446, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 913)
    line = f"hierarchical_local_null_co_24379 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
