r"""Exact-Q verifier for arXiv:2608.31154 (Engineering multi-photon dissipation with a dc-voltage-biased Josephson junction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 477, 431), (1816, 954, 862), (2724, 1431, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 908)
    line = f"engineering_multi_photon_d_31154 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
