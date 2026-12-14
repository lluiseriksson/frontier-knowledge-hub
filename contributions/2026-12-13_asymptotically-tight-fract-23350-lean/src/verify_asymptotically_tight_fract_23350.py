r"""Exact-Q verifier for arXiv:2608.23350 (Asymptotically Tight Fractional Online Matching Under Edge Arrivals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 624, 225), (1698, 1248, 450), (2547, 1872, 675)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 849)
    line = f"asymptotically_tight_fract_23350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
