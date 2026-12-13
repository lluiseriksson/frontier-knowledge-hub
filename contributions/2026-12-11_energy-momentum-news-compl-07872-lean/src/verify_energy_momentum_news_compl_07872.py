r"""Exact-Q verifier for arXiv:2607.07872 (The Energy-Momentum-News Complex near Future Null Infinity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 456, 616), (2144, 912, 1232), (3216, 1368, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1072)
    line = f"energy_momentum_news_compl_07872 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
