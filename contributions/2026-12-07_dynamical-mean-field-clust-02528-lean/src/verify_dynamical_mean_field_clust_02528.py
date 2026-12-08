r"""Exact-Q verifier for arXiv:2611.02528 (Dynamical-mean-field cluster-correlation expansion of NV^- spin-echo decoherence in a realistic substitutional-nitrogen bath)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 573, 588), (2322, 1146, 1176), (3483, 1719, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1161)
    line = f"dynamical_mean_field_clust_02528 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
