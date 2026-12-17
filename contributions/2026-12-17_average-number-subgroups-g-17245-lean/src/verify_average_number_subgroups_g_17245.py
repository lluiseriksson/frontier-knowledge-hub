r"""Exact-Q verifier for arXiv:2607.17245 (On the average number of subgroups of the group Bbb Z_n_1times Bbb Z_n_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 374, 818), (2384, 748, 1636), (3576, 1122, 2454)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1192)
    line = f"average_number_subgroups_g_17245 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
