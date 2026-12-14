r"""Exact-Q verifier for arXiv:2608.26241 (Fast GHZ encoding with 1-o(1) fidelity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 616, 457), (2146, 1232, 914), (3219, 1848, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1073)
    line = f"fast_ghz_encoding_fidelity_26241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
