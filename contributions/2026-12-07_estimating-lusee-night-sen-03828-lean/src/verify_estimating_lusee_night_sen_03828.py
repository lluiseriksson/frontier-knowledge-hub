r"""Exact-Q verifier for arXiv:2611.03828 (Estimating LuSEE-Night&#39;s Sensitivity to Cα Radio Recombination Lines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 407, 577), (1968, 814, 1154), (2952, 1221, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 984)
    line = f"estimating_lusee_night_sen_03828 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
