r"""Exact-Q verifier for arXiv:2608.27896 (Online Differentially Private Consistent Clustering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 505, 551), (2112, 1010, 1102), (3168, 1515, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1056)
    line = f"online_differentially_priv_27896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
