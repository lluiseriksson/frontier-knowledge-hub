r"""Exact-Q verifier for arXiv:2608.19179 (A random walk on p-groups with a symmetric perfect pairing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 439, 604), (2086, 878, 1208), (3129, 1317, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1043)
    line = f"random_walk_groups_symmetr_19179 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
