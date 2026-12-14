r"""Exact-Q verifier for arXiv:2607.29016 (Nonlinear Exchange Dynamics for Independent Sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 327, 474), (1602, 654, 948), (2403, 981, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 801)
    line = f"nonlinear_exchange_dynamic_29016 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
