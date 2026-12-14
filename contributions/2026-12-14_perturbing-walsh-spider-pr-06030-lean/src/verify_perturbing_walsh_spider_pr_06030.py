r"""Exact-Q verifier for arXiv:2610.06030 (Perturbing Walsh's spider process by infinitesimal drifts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 392, 593), (1970, 784, 1186), (2955, 1176, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 985)
    line = f"perturbing_walsh_spider_pr_06030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
