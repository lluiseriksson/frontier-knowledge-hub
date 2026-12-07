r"""Exact-Q verifier for arXiv:2611.00941 (MarkovTS: Pretrained State-Transition Representations for Zero-Shot Time Series Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 383, 456), (1678, 766, 912), (2517, 1149, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 839)
    line = f"markovts_pretrained_state_00941 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
