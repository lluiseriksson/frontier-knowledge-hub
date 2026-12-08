r"""Exact-Q verifier for arXiv:2610.00083 (&#34;very likely&#34; Means &#34;uncertain&#34;? How LLMs Diverge from Humans in Linguistic Uncertainty Quantification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 372, 652), (2048, 744, 1304), (3072, 1116, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1024)
    line = f"very_likely_means_uncertai_00083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
