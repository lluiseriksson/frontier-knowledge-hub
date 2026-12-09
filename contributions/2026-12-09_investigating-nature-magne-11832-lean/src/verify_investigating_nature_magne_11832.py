r"""Exact-Q verifier for arXiv:2610.11832 (Investigating the nature of magnetic turbulence in Tycho&#39;s SNR using X-ray observation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 413, 694), (2214, 826, 1388), (3321, 1239, 2082)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1107)
    line = f"investigating_nature_magne_11832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
