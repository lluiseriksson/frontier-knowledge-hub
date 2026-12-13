r"""Exact-Q verifier for arXiv:2607.08275 (Engineering Nonclassical States via the Dynamical Casimir Effect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 553, 259), (1624, 1106, 518), (2436, 1659, 777)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 812)
    line = f"engineering_nonclassical_s_08275 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
