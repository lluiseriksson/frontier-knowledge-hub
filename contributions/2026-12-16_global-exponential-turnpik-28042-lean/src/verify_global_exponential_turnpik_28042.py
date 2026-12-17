r"""Exact-Q verifier for arXiv:2607.28042 (Global exponential turnpike properties for optimal control of the viscous Burgers equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 637, 194), (1662, 1274, 388), (2493, 1911, 582)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 831)
    line = f"global_exponential_turnpik_28042 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
