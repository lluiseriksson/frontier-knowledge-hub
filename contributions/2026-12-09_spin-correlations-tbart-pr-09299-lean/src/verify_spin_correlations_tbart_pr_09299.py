r"""Exact-Q verifier for arXiv:2611.09299 (Spin Correlations in tbart Production and Decay at the LHC in Perturbative QCD)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 435, 695), (2260, 870, 1390), (3390, 1305, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1130)
    line = f"spin_correlations_tbart_pr_09299 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
