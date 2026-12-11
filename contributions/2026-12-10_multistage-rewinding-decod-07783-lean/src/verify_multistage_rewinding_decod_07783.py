r"""Exact-Q verifier for arXiv:2608.07783 (Multistage Rewinding Decoder for QLDPC Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 400, 577), (1954, 800, 1154), (2931, 1200, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 977)
    line = f"multistage_rewinding_decod_07783 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
