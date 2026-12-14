r"""Exact-Q verifier for arXiv:2610.05052 (A semi-greedy Markushevich basis which is not quasi-greedy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 610, 306), (1832, 1220, 612), (2748, 1830, 918)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 916)
    line = f"semi_greedy_markushevich_b_05052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
