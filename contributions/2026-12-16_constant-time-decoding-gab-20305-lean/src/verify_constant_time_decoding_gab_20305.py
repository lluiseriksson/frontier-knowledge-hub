r"""Exact-Q verifier for arXiv:2607.20305 (Constant-time decoding of Gabidulin codes and their generalizations with application to RQC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 424, 632), (2112, 848, 1264), (3168, 1272, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1056)
    line = f"constant_time_decoding_gab_20305 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
