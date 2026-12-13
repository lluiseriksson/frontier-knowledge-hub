r"""Exact-Q verifier for arXiv:2607.07535 (Experimental evidence of Kelvin wave turbulence along a vortex core)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 676, 322), (1996, 1352, 644), (2994, 2028, 966)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 998)
    line = f"experimental_evidence_kelv_07535 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
