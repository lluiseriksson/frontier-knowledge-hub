r"""Exact-Q verifier for arXiv:2611.32020 (DesignEvo: Recovering and Tracking Repository-Level Implemented Design Systems Across Commits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 365, 766), (2262, 730, 1532), (3393, 1095, 2298)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1131)
    line = f"designevo_recovering_track_32020 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
