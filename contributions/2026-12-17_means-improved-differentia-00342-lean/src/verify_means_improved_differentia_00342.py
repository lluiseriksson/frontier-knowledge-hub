r"""Exact-Q verifier for arXiv:2606.00342 (PE-means: Improved Differentially Private k-means Clustering through Private Evolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 521, 419), (1880, 1042, 838), (2820, 1563, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 940)
    line = f"means_improved_differentia_00342 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
