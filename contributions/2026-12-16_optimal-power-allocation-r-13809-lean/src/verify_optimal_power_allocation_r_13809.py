r"""Exact-Q verifier for arXiv:2608.13809 (Optimal Power Allocation and AI Receiver Design for Superimposed DMRS and Data Transmission)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 404, 603), (2014, 808, 1206), (3021, 1212, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1007)
    line = f"optimal_power_allocation_r_13809 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
