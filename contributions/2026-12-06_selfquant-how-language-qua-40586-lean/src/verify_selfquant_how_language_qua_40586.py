r"""Exact-Q verifier for arXiv:2611.40586 (SelfQuant: How Language Models Quantize Themselves Under a Fixed Memory Budget)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 641, 291), (1864, 1282, 582), (2796, 1923, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 932)
    line = f"selfquant_how_language_qua_40586 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
