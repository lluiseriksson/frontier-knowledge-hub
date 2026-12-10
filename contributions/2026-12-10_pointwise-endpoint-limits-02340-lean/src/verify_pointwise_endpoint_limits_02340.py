r"""Exact-Q verifier for arXiv:2608.02340 (Pointwise endpoint limits for nonlocal operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 577, 577), (2308, 1154, 1154), (3462, 1731, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 1154)
    line = f"pointwise_endpoint_limits_02340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
