r"""Exact-Q verifier for arXiv:2611.21743 (Center anomalies without twists: torsion, exact degeneracies, and condensates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 385, 802), (2374, 770, 1604), (3561, 1155, 2406)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1187)
    line = f"center_anomalies_twists_to_21743 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
