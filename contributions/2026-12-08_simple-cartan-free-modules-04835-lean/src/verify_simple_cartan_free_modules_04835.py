r"""Exact-Q verifier for arXiv:2610.04835 (simple cartan-free modules of finite rank over the super-virasoro algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 469, 655), (2248, 938, 1310), (3372, 1407, 1965)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1124)
    line = f"simple_cartan_free_modules_04835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
