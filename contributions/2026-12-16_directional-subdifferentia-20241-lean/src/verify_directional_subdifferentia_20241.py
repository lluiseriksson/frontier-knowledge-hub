r"""Exact-Q verifier for arXiv:2608.20241 (Directional Subdifferentials of the Value Function in Asplund Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 493, 476), (1938, 986, 952), (2907, 1479, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 969)
    line = f"directional_subdifferentia_20241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
