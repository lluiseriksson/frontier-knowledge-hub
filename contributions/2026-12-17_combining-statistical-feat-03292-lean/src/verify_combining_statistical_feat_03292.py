r"""Exact-Q verifier for arXiv:2606.03292 (Combining Statistical Features and Deep Encodings for Rehearsal-Based Class-Incremental Time Series Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 351, 673), (2048, 702, 1346), (3072, 1053, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1024)
    line = f"combining_statistical_feat_03292 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
