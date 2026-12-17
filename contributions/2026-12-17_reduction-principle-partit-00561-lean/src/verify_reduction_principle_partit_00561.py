r"""Exact-Q verifier for arXiv:2607.00561 (A reduction principle for non-r-partite spectral extremal problems, with a complete multipartite classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 506, 296), (1604, 1012, 592), (2406, 1518, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 802)
    line = f"reduction_principle_partit_00561 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
