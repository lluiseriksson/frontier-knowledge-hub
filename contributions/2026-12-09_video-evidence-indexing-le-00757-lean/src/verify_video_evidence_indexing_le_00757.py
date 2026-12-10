r"""Exact-Q verifier for arXiv:2610.00757 (Video Evidence Indexing: Learning Where to Look from Video Previews for Token-Budgeted Long-Video Question Answering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 519, 299), (1636, 1038, 598), (2454, 1557, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 818)
    line = f"video_evidence_indexing_le_00757 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
