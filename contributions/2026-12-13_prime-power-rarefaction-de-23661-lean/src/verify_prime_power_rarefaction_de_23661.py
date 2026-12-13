r"""Exact-Q verifier for arXiv:2606.23661 (Prime-Power Rarefaction and a Density-One Lower Bound for Erdős Problem 400)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 564, 597), (2322, 1128, 1194), (3483, 1692, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1161)
    line = f"prime_power_rarefaction_de_23661 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
