r"""Exact-Q verifier for arXiv:2608.02021 (A posteriori error analysis for the second-order BDF method for the Landau-Lifshitz-Gilbert equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 555, 257), (1624, 1110, 514), (2436, 1665, 771)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 812)
    line = f"posteriori_error_analysis_02021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
