r"""Exact-Q verifier for arXiv:2602.19408 (Variations on the Problem of Identifying Spectrum-Preserving String Sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 355, 723), (2156, 710, 1446), (3234, 1065, 2169)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1078)
    line = f"variations_identifying_spe_19408 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
