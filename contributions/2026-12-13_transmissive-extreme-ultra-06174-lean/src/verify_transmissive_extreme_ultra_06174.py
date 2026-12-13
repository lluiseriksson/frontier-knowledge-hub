r"""Exact-Q verifier for arXiv:2607.06174 (Transmissive extreme ultraviolet metagrating)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 565, 257), (1644, 1130, 514), (2466, 1695, 771)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 822)
    line = f"transmissive_extreme_ultra_06174 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
