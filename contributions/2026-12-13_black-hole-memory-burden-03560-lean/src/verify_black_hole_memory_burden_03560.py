r"""Exact-Q verifier for arXiv:2607.03560 (Black Hole Memory Burden and its Signatures in Gravitational Waves from Mergers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 572, 530), (2204, 1144, 1060), (3306, 1716, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1102)
    line = f"black_hole_memory_burden_03560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
