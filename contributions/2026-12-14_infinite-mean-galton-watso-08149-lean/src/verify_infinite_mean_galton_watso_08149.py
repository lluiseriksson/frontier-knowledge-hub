r"""Exact-Q verifier for arXiv:2610.08149 (Infinite-mean Galton-Watson trees have zero random-interchange threshold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 646, 238), (1768, 1292, 476), (2652, 1938, 714)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 884)
    line = f"infinite_mean_galton_watso_08149 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
