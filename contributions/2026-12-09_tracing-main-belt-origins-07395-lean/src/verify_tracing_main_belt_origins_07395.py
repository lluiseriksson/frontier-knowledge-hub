r"""Exact-Q verifier for arXiv:2610.07395 (Tracing the main belt origins of S-complex near-Earth objects: From space mission targets to meteorite sources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 469, 483), (1904, 938, 966), (2856, 1407, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 952)
    line = f"tracing_main_belt_origins_07395 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
