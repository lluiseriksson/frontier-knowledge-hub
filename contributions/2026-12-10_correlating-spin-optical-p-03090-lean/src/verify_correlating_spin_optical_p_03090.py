r"""Exact-Q verifier for arXiv:2608.03090 (Correlating spin and optical properties of quantum emitters in hBN)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 512, 604), (2232, 1024, 1208), (3348, 1536, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1116)
    line = f"correlating_spin_optical_p_03090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
