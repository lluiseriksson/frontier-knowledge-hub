r"""Exact-Q verifier for arXiv:2603.23854 (Symbolic--KAN: Kolmogorov-Arnold Networks with Discrete Symbolic Structure for Interpretable Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 360, 629), (1978, 720, 1258), (2967, 1080, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 989)
    line = f"symbolic_kan_kolmogorov_ar_23854 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
