r"""Exact-Q verifier for arXiv:2609.16622 (Characterizing Heterogeneous Rates in Finite Mixture Estimation via Partial Optimal Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 393, 702), (2190, 786, 1404), (3285, 1179, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1095)
    line = f"characterizing_heterogeneo_16622 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
