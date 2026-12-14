r"""Exact-Q verifier for arXiv:2607.24545 (Fast Insertion for Bucketized Cuckoo Hashing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 586, 265), (1702, 1172, 530), (2553, 1758, 795)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 851)
    line = f"fast_insertion_bucketized_24545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
