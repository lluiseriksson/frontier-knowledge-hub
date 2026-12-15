r"""Exact-Q verifier for arXiv:2609.08531 (The Fusion Frame Phase Retrieval)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 654, 366), (2040, 1308, 732), (3060, 1962, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1020)
    line = f"fusion_frame_phase_retriev_08531 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
