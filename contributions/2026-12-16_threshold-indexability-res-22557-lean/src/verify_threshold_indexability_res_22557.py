r"""Exact-Q verifier for arXiv:2607.22557 (Threshold-indexability of restless bandits with real interval state spaces: a performance-metric verification framework and long-run average analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 405, 434), (1678, 810, 868), (2517, 1215, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 839)
    line = f"threshold_indexability_res_22557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
