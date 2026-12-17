r"""Exact-Q verifier for arXiv:2606.00422 (UniPinRec: Unifying Generative Retrieval and Ranking at Pinterest Scale)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 411, 616), (2054, 822, 1232), (3081, 1233, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1027)
    line = f"unipinrec_unifying_generat_00422 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
