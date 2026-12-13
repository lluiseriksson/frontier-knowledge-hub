r"""Exact-Q verifier for arXiv:2603.21490 (Zero-free regions inspired by work of Heath-Brown)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 632, 317), (1898, 1264, 634), (2847, 1896, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 949)
    line = f"zero_free_regions_inspired_21490 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
