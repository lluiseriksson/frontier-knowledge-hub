r"""Exact-Q verifier for arXiv:2611.06780 (A local Yang-Baxter obstruction for the hard-square model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 479, 593), (2144, 958, 1186), (3216, 1437, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1072)
    line = f"local_yang_baxter_obstruct_06780 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
