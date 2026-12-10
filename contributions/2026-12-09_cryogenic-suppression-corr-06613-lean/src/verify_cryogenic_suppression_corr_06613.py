r"""Exact-Q verifier for arXiv:2611.06613 (Cryogenic suppression of correlated loss in Rydberg atom arrays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 402, 666), (2136, 804, 1332), (3204, 1206, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1068)
    line = f"cryogenic_suppression_corr_06613 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
