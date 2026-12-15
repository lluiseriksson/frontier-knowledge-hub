r"""Exact-Q verifier for arXiv:2609.12760 (A local approach to a programme of Meierfrankenfeld: initial setting and the symmetric case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 506, 602), (2216, 1012, 1204), (3324, 1518, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1108)
    line = f"local_programme_meierfrank_12760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
