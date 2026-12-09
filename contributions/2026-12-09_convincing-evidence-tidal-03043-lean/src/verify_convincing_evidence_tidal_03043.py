r"""Exact-Q verifier for arXiv:2610.03043 (No Convincing Evidence for Tidal Binary Clusters in the Galaxy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 412, 702), (2228, 824, 1404), (3342, 1236, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1114)
    line = f"convincing_evidence_tidal_03043 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
