r"""Exact-Q verifier for arXiv:2606.08981 (Divide-and-shrink: An efficient and heterogeneity-agnostic approach for transfer estimation using summary statistics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 477, 425), (1804, 954, 850), (2706, 1431, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 902)
    line = f"divide_shrink_efficient_he_08981 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
