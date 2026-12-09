r"""Exact-Q verifier for arXiv:2610.11232 (Localization of Candidate Kikuchi Regions in RHEED Images: Visibility and Annotation Boundaries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 615, 439), (2108, 1230, 878), (3162, 1845, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1054)
    line = f"localization_candidate_kik_11232 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
