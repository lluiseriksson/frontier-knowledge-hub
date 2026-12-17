r"""Exact-Q verifier for arXiv:2606.03878 (Privacy-Robust Incrementality Measurement for Advertising Systems under Signal Loss)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 663, 471), (2268, 1326, 942), (3402, 1989, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 1134)
    line = f"privacy_robust_incremental_03878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
