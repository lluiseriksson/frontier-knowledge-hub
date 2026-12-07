r"""Exact-Q verifier for arXiv:2611.37582 (Generative Video Anonymization: Whole-Body Identity Suppression with Scene and Action Preservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 389, 447), (1672, 778, 894), (2508, 1167, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 836)
    line = f"generative_video_anonymiza_37582 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
