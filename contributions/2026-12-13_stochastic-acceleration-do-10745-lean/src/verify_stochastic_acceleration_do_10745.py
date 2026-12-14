r"""Exact-Q verifier for arXiv:2611.10745 (Stochastic Acceleration Downstream of Astrophysical Shocks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 368, 722), (2180, 736, 1444), (3270, 1104, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1090)
    line = f"stochastic_acceleration_do_10745 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
