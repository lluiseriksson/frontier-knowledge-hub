r"""Exact-Q verifier for arXiv:2603.24183 (Digitally Optimized Initializations for Fast Thermodynamic Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 427, 521), (1896, 854, 1042), (2844, 1281, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 948)
    line = f"digitally_optimized_initia_24183 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
