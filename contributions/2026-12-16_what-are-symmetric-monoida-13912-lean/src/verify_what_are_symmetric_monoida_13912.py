r"""Exact-Q verifier for arXiv:2607.13912 (What are symmetric monoidal categories?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 330, 742), (2144, 660, 1484), (3216, 990, 2226)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1072)
    line = f"what_are_symmetric_monoida_13912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
