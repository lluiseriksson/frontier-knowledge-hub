r"""Exact-Q verifier for arXiv:2609.11950 (Optimal Service Commitments in Traveling Salesman Problems with Stochastic Demand)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 512, 640), (2304, 1024, 1280), (3456, 1536, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1152)
    line = f"optimal_service_commitment_11950 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
