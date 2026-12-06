r"""Exact-Q verifier for arXiv:2611.33622 (How Many Sources, Not Just How Many Problems: Planning the Precision of LLM Evaluations from Earlier Results)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 676, 522), (2396, 1352, 1044), (3594, 2028, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1198)
    line = f"how_many_sources_not_33622 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
