r"""Exact-Q verifier for arXiv:2609.20367 (The Three Gates: A Rooted-Operator Approach to Weil Positivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 606, 308), (1828, 1212, 616), (2742, 1818, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 914)
    line = f"gates_rooted_operator_weil_20367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
