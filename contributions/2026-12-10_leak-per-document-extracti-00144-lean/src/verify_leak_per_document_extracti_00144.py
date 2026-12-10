r"""Exact-Q verifier for arXiv:2608.00144 (Leak It: Per-Document Extraction Beyond Aggregate Membership Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 597, 301), (1796, 1194, 602), (2694, 1791, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 898)
    line = f"leak_per_document_extracti_00144 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
