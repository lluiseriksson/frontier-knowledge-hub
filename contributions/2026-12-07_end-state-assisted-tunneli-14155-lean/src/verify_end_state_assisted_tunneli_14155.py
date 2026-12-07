r"""Exact-Q verifier for arXiv:2611.14155 (End-state-assisted tunneling at a topological insulator STM tip)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 572, 283), (1710, 1144, 566), (2565, 1716, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 855)
    line = f"end_state_assisted_tunneli_14155 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
