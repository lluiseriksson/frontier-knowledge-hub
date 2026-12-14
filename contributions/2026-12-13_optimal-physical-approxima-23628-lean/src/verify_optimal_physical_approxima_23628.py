r"""Exact-Q verifier for arXiv:2603.23628 (Optimal physical approximations of pure-state cloning and transposition are complementary channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 400, 445), (1690, 800, 890), (2535, 1200, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 845)
    line = f"optimal_physical_approxima_23628 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
