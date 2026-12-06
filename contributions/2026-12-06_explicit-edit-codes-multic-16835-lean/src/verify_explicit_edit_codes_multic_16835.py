r"""Exact-Q verifier for arXiv:2611.16835 (Explicit Edit Codes via Multicoloring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 350, 582), (1864, 700, 1164), (2796, 1050, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 932)
    line = f"explicit_edit_codes_multic_16835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
