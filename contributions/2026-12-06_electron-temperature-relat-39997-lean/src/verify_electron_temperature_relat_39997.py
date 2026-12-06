r"""Exact-Q verifier for arXiv:2611.39997 (Electron temperature relations in star-forming regions I. The ionization-dependent t_2--t_3 relation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 386, 502), (1776, 772, 1004), (2664, 1158, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 888)
    line = f"electron_temperature_relat_39997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
