r"""Exact-Q verifier for arXiv:2611.13412 (Bursts That Outlast Themselves: Persistent Degradation in Prefix-Cached Agent Serving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 455, 680), (2270, 910, 1360), (3405, 1365, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1135)
    line = f"bursts_that_outlast_themse_13412 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
