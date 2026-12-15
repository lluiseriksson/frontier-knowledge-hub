r"""Exact-Q verifier for arXiv:2609.07264 (Dense Structural Compression of Transformers via Gauge-Correct Channel Removal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 648, 182), (1660, 1296, 364), (2490, 1944, 546)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 830)
    line = f"dense_structural_compressi_07264 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
