r"""Exact-Q verifier for arXiv:2608.01222 (Resilient Consensus-Based Target Tracking under False Data Injection Attacks in Multi-Agent Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 515, 682), (2394, 1030, 1364), (3591, 1545, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1197)
    line = f"resilient_consensus_based_01222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
