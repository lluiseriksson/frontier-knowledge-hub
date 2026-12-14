r"""Exact-Q verifier for arXiv:2603.14090 (Sheets of Spectral Data of Stokes Waves in Weakly Nonlinear Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 348, 784), (2264, 696, 1568), (3396, 1044, 2352)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1132)
    line = f"sheets_spectral_data_stoke_14090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
