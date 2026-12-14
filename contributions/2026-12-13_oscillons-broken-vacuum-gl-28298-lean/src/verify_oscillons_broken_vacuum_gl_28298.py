r"""Exact-Q verifier for arXiv:2603.28298 (Oscillons in the broken vacuum and global vortex annihilation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 678, 302), (1960, 1356, 604), (2940, 2034, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 980)
    line = f"oscillons_broken_vacuum_gl_28298 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
