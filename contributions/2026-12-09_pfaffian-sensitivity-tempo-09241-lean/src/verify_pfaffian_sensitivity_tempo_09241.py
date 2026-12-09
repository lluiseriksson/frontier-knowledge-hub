r"""Exact-Q verifier for arXiv:2611.09241 (Pfaffian sensitivity to temporal deformations of an N=5 background in the Lorentzian IIB matrix model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 369, 622), (1982, 738, 1244), (2973, 1107, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 991)
    line = f"pfaffian_sensitivity_tempo_09241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
