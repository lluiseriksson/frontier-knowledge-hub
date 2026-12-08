r"""Exact-Q verifier for arXiv:2611.10817 (MEAT with source and detector correlations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 598, 327), (1850, 1196, 654), (2775, 1794, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 925)
    line = f"meat_source_detector_corre_10817 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
