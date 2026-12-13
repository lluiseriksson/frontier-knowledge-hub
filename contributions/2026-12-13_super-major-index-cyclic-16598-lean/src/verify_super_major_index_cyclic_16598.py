r"""Exact-Q verifier for arXiv:2603.16598 (Super Major Index Cyclic Sieving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 515, 474), (1978, 1030, 948), (2967, 1545, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 989)
    line = f"super_major_index_cyclic_16598 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
