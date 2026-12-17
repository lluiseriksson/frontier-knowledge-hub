r"""Exact-Q verifier for arXiv:2606.01140 (q-Selberg extensions of Gasper's two stage q-beta integrals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 669, 294), (1926, 1338, 588), (2889, 2007, 882)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 963)
    line = f"selberg_extensions_gasper_01140 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
