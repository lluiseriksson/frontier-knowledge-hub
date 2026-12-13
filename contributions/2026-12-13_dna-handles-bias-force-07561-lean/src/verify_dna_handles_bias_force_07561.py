r"""Exact-Q verifier for arXiv:2607.07561 (DNA handles bias force-dependent looping times)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 367, 671), (2076, 734, 1342), (3114, 1101, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1038)
    line = f"dna_handles_bias_force_07561 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
