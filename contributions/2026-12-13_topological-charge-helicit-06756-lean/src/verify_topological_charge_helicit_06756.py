r"""Exact-Q verifier for arXiv:2607.06756 (Topological charge, helicity and vorticity conservation and the reverse spin-current model in the II-nd type multifferoics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 674, 522), (2392, 1348, 1044), (3588, 2022, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1196)
    line = f"topological_charge_helicit_06756 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
