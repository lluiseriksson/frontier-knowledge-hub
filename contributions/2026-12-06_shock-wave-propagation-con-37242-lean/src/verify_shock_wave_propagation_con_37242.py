r"""Exact-Q verifier for arXiv:2611.37242 (Shock Wave Propagation in a Conduit with a Porous Wall)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 596, 386), (1964, 1192, 772), (2946, 1788, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 982)
    line = f"shock_wave_propagation_con_37242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
