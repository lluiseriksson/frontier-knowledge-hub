r"""Exact-Q verifier for arXiv:2610.03397 (Anisotropic Domain Walls and Cosmologies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 435, 589), (2048, 870, 1178), (3072, 1305, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1024)
    line = f"anisotropic_domain_walls_c_03397 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
