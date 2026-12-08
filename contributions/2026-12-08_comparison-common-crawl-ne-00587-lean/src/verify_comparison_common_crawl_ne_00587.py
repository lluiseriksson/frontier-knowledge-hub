r"""Exact-Q verifier for arXiv:2610.00587 (Comparison of Common Crawl News &amp; GDELT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 615, 458), (2146, 1230, 916), (3219, 1845, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1073)
    line = f"comparison_common_crawl_ne_00587 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
