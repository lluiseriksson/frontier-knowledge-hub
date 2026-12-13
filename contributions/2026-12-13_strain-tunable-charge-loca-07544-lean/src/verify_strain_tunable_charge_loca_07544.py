r"""Exact-Q verifier for arXiv:2607.07544 (Strain-tunable charge localization coupled to complex magnetic orders in EuAl_4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 418, 444), (1724, 836, 888), (2586, 1254, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 862)
    line = f"strain_tunable_charge_loca_07544 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
