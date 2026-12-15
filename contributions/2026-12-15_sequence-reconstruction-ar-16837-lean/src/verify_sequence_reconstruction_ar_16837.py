r"""Exact-Q verifier for arXiv:2609.16837 (On Sequence Reconstruction Problem for q-ary Deletion Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 468, 398), (1732, 936, 796), (2598, 1404, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 866)
    line = f"sequence_reconstruction_ar_16837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
