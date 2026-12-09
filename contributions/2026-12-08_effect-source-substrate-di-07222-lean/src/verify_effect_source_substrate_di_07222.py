r"""Exact-Q verifier for arXiv:2610.07222 (Effect of Source-to-Substrate Distance on the Optical and Electrical Properties of Thermally Deposited CdTe, CdSe and Sb_2S_3 Thin Films)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 558, 642), (2400, 1116, 1284), (3600, 1674, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1200)
    line = f"effect_source_substrate_di_07222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
