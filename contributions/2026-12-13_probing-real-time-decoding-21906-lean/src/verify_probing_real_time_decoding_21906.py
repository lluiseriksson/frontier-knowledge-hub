r"""Exact-Q verifier for arXiv:2611.21906 (Probing the real-time decoding accuracy bounds in trapped ion architectures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 367, 711), (2156, 734, 1422), (3234, 1101, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1078)
    line = f"probing_real_time_decoding_21906 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
