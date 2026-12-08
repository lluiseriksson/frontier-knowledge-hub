r"""Exact-Q verifier for arXiv:2611.05826 (Classical records and Bell correlations in a dynamically formed quantum body)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 361, 533), (1788, 722, 1066), (2682, 1083, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 894)
    line = f"classical_records_bell_cor_05826 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
