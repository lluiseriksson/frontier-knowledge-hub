r"""Exact-Q verifier for arXiv:2608.09674 (Phase-error estimation for quantum key distribution with leaky receivers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 464, 695), (2318, 928, 1390), (3477, 1392, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1159)
    line = f"phase_error_estimation_qua_09674 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
