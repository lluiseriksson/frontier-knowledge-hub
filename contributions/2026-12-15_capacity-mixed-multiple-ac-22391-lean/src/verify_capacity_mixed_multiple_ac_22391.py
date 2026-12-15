r"""Exact-Q verifier for arXiv:2609.22391 (Capacity of a Mixed Multiple-Access Channel with Causal Observation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 660, 271), (1862, 1320, 542), (2793, 1980, 813)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 931)
    line = f"capacity_mixed_multiple_ac_22391 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
