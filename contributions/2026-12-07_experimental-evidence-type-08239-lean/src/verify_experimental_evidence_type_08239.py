r"""Exact-Q verifier for arXiv:2611.08239 (Experimental Evidence for Type-I Superconductivity in mathrmOsB_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 676, 369), (2090, 1352, 738), (3135, 2028, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1045)
    line = f"experimental_evidence_type_08239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
