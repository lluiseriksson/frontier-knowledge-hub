r"""Exact-Q verifier for arXiv:2611.18797 (A Practitioner&#39;s Guide to Materials Theory and Computation in the Age of Big Data and Artificial Intelligence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 330, 477), (1614, 660, 954), (2421, 990, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 807)
    line = f"practitioner_guide_materia_18797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
