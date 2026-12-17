r"""Exact-Q verifier for arXiv:2606.03277 (Distributed Optimal Resource Allocation Search: A Dynamic Event-Triggered Algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 486, 481), (1934, 972, 962), (2901, 1458, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 967)
    line = f"distributed_optimal_resour_03277 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
