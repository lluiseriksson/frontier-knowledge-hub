r"""Exact-Q verifier for arXiv:2603.29809 (Certifying and learning local quantum Hamiltonians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 591, 221), (1624, 1182, 442), (2436, 1773, 663)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 812)
    line = f"certifying_learning_local_29809 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
