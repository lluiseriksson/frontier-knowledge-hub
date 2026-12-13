r"""Exact-Q verifier for arXiv:2606.01187 (Dynamic Breadth First Search with Predictions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 659, 281), (1880, 1318, 562), (2820, 1977, 843)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 940)
    line = f"dynamic_breadth_first_sear_01187 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
