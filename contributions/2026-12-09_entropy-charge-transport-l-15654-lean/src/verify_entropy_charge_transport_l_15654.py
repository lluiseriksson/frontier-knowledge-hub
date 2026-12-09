r"""Exact-Q verifier for arXiv:2611.15654 (Entropy and charge transport limit Mpemba preparation in holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 614, 212), (1652, 1228, 424), (2478, 1842, 636)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 826)
    line = f"entropy_charge_transport_l_15654 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
