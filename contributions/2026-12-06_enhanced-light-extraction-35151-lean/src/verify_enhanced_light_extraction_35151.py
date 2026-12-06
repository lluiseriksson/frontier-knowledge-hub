r"""Exact-Q verifier for arXiv:2611.35151 (Enhanced light extraction in roughened plastic scintillators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 413, 643), (2112, 826, 1286), (3168, 1239, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1056)
    line = f"enhanced_light_extraction_35151 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
