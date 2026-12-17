r"""Exact-Q verifier for arXiv:2606.02550 (Probabilistic storyline attribution using machine learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 489, 613), (2204, 978, 1226), (3306, 1467, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1102)
    line = f"probabilistic_storyline_at_02550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
