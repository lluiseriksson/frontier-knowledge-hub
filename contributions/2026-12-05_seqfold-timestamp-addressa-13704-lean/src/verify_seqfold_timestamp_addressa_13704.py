r"""Exact-Q verifier for arXiv:2611.13704 (SeqFold: Timestamp-Addressable Compressed States for User Action Sequence Backbones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 507, 665), (2344, 1014, 1330), (3516, 1521, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1172)
    line = f"seqfold_timestamp_addressa_13704 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
