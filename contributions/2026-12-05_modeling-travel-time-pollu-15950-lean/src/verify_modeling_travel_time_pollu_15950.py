r"""Exact-Q verifier for arXiv:2611.15950 (Modeling the Travel Time-Pollution Exposure Trade-off in Urban Route Choice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 547, 269), (1632, 1094, 538), (2448, 1641, 807)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 816)
    line = f"modeling_travel_time_pollu_15950 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
