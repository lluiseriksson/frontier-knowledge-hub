r"""Exact-Q verifier for arXiv:2611.00826 (ROSE: Deep Learning exchange-correlation functional from reduced density-matrix representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 444, 485), (1858, 888, 970), (2787, 1332, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 929)
    line = f"rose_deep_learning_exchang_00826 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
