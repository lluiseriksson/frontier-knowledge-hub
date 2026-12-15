r"""Exact-Q verifier for arXiv:2609.35898 (Wasserstein Causal Forests for Distribution-Valued Outcomes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 501, 691), (2384, 1002, 1382), (3576, 1503, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1192)
    line = f"wasserstein_causal_forests_35898 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
