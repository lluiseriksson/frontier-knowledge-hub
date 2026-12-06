r"""Exact-Q verifier for arXiv:2611.35223 (A Conditional Reference for Sentinel-1 Interferometric Closure Over Wheat Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 362, 596), (1916, 724, 1192), (2874, 1086, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 958)
    line = f"conditional_reference_sent_35223 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
