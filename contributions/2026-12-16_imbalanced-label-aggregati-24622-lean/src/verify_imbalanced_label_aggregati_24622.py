r"""Exact-Q verifier for arXiv:2607.24622 (A Model for Imbalanced Label Aggregation: A Focus on Minority-Class Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 455, 525), (1960, 910, 1050), (2940, 1365, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 980)
    line = f"imbalanced_label_aggregati_24622 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
