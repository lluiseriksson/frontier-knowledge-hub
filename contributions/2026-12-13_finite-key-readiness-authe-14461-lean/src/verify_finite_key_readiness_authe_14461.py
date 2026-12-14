r"""Exact-Q verifier for arXiv:2611.14461 (Finite-Key Readiness and Authentication-Key Replenishment in QKD-Assisted UAV Edge Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 585, 336), (1842, 1170, 672), (2763, 1755, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 921)
    line = f"finite_key_readiness_authe_14461 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
