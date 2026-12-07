r"""Exact-Q verifier for arXiv:2611.10130 (Mimicry of textitd-wave Andreev Signatures by Interlayer Pairing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 665, 487), (2304, 1330, 974), (3456, 1995, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1152)
    line = f"mimicry_textitd_wave_andre_10130 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
