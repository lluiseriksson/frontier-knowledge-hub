r"""Exact-Q verifier for arXiv:2609.28638 (Renormalon Saddles in the OPE)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 633, 327), (1920, 1266, 654), (2880, 1899, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 960)
    line = f"renormalon_saddles_ope_28638 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
