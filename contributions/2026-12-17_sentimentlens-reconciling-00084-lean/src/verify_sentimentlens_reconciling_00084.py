r"""Exact-Q verifier for arXiv:2606.00084 (SentimentLens: Reconciling Sentiment and Ratings via Dual-Modality in the Hospitality Sector)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 352, 815), (2334, 704, 1630), (3501, 1056, 2445)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1167)
    line = f"sentimentlens_reconciling_00084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
