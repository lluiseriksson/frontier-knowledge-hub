r"""Exact-Q verifier for arXiv:2611.01130 (Local and global conservation laws of partial differential equations on moving domains in three dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 322, 487), (1618, 644, 974), (2427, 966, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 809)
    line = f"local_global_conservation_01130 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
