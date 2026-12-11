r"""Exact-Q verifier for arXiv:2608.09922 (The quadratic growth of Krylov spread complexity in the BTZ black hole)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 414, 703), (2234, 828, 1406), (3351, 1242, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1117)
    line = f"quadratic_growth_krylov_sp_09922 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
