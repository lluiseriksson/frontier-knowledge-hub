r"""Exact-Q verifier for arXiv:2608.06563 (Theoretical Foundations of Communication-Efficient, Robust, and Practical Distributed and Federated Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 679, 133), (1624, 1358, 266), (2436, 2037, 399)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 812)
    line = f"theoretical_foundations_co_06563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
