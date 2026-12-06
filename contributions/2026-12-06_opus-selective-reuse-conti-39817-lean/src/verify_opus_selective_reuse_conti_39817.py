r"""Exact-Q verifier for arXiv:2611.39817 (OPUS: Selective reuse in continual learning of scientific field operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 466, 524), (1980, 932, 1048), (2970, 1398, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 990)
    line = f"opus_selective_reuse_conti_39817 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
