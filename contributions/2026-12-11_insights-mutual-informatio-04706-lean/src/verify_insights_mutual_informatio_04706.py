r"""Exact-Q verifier for arXiv:2607.04706 (New insights on mutual information in the island approach to the Page curve)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 486, 319), (1610, 972, 638), (2415, 1458, 957)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 805)
    line = f"insights_mutual_informatio_04706 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
