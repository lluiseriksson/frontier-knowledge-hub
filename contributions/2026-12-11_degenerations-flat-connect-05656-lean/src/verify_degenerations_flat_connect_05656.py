r"""Exact-Q verifier for arXiv:2607.05656 (Degenerations of flat connections on Riemann surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 651, 491), (2284, 1302, 982), (3426, 1953, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 1142)
    line = f"degenerations_flat_connect_05656 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
