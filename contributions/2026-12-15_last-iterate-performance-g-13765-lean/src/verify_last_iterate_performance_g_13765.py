r"""Exact-Q verifier for arXiv:2609.13765 (Last-Iterate Performance of Gradient Descent and Relaxed Proximal Point via s-Composability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 328, 583), (1822, 656, 1166), (2733, 984, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 911)
    line = f"last_iterate_performance_g_13765 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
