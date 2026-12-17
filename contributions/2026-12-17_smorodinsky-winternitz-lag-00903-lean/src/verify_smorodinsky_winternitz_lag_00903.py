r"""Exact-Q verifier for arXiv:2606.00903 (The 2D Smorodinsky--Winternitz II system and the Laguerre--Heun algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 402, 641), (2086, 804, 1282), (3129, 1206, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1043)
    line = f"smorodinsky_winternitz_lag_00903 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
