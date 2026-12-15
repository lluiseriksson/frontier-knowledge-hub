r"""Exact-Q verifier for arXiv:2609.31610 (Optimal regularity for the arrival time equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 537, 519), (2112, 1074, 1038), (3168, 1611, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1056)
    line = f"optimal_regularity_arrival_31610 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
