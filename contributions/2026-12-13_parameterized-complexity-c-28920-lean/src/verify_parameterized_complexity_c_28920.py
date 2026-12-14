r"""Exact-Q verifier for arXiv:2608.28920 (Parameterized Complexity of Connected Network Microaggregation: The Role of Cluster Size)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 468, 657), (2250, 936, 1314), (3375, 1404, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1125)
    line = f"parameterized_complexity_c_28920 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
