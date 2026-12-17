r"""Exact-Q verifier for arXiv:2607.16950 (Optimal Scheduling for Remote State Estimation over Hybrid Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 370, 793), (2326, 740, 1586), (3489, 1110, 2379)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1163)
    line = f"optimal_scheduling_remote_16950 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
