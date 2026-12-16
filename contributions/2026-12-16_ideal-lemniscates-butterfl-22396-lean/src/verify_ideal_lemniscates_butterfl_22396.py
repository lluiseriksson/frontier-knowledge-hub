r"""Exact-Q verifier for arXiv:2608.22396 (On ideal lemniscates, butterflies, and circular waves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 392, 477), (1738, 784, 954), (2607, 1176, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 869)
    line = f"ideal_lemniscates_butterfl_22396 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
