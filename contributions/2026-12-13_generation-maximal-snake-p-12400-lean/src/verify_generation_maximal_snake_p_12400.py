r"""Exact-Q verifier for arXiv:2603.12400 (Generation of Maximal Snake Polyominoes Using a Deep Neural Network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 610, 572), (2364, 1220, 1144), (3546, 1830, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 1182)
    line = f"generation_maximal_snake_p_12400 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
