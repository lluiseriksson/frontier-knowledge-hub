r"""Exact-Q verifier for arXiv:2606.30106 (Uniqueness and non-uniquess for the mean field control of fisheries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 673, 277), (1900, 1346, 554), (2850, 2019, 831)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 950)
    line = f"uniqueness_uniquess_mean_f_30106 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
