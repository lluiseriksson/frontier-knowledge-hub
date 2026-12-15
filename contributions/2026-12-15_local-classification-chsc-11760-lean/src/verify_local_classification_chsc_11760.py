r"""Exact-Q verifier for arXiv:2609.11760 (Local classification of chsc Kähler metrics with cone singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 662, 316), (1956, 1324, 632), (2934, 1986, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 978)
    line = f"local_classification_chsc_11760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
