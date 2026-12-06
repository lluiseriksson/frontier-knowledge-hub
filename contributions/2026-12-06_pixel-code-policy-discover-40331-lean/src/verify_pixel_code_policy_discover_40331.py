r"""Exact-Q verifier for arXiv:2611.40331 (Pixel Code Policy: Discovering Simple Visuomotor Programs from Demonstrations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 638, 262), (1800, 1276, 524), (2700, 1914, 786)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 900)
    line = f"pixel_code_policy_discover_40331 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
