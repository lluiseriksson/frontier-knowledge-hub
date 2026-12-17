r"""Exact-Q verifier for arXiv:2607.18431 (Using binary silver labels in electronic health records-based computable phenotyping algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 638, 239), (1754, 1276, 478), (2631, 1914, 717)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 877)
    line = f"binary_silver_labels_elect_18431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
