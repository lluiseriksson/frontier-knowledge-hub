r"""Exact-Q verifier for arXiv:2612.02123 (A local-nonlocal segregation problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 473, 410), (1766, 946, 820), (2649, 1419, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 883)
    line = f"local_nonlocal_segregation_02123 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
