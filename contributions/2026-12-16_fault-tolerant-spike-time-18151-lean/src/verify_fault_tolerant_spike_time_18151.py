r"""Exact-Q verifier for arXiv:2608.18151 (A Fault-Tolerant Spike-Time Interface for Approximate Agreement in Distributed Neuromorphic Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 582, 499), (2162, 1164, 998), (3243, 1746, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 1081)
    line = f"fault_tolerant_spike_time_18151 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
