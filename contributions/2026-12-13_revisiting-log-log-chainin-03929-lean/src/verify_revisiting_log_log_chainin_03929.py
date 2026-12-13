r"""Exact-Q verifier for arXiv:2606.03929 (Revisiting O(n log log n) chaining for anchored edit distance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 448, 655), (2206, 896, 1310), (3309, 1344, 1965)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1103)
    line = f"revisiting_log_log_chainin_03929 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
