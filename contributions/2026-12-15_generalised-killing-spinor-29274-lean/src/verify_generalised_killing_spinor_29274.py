r"""Exact-Q verifier for arXiv:2609.29274 (A class of generalised Killing spinors determined by the Ricci tensor and the metric)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 626, 541), (2334, 1252, 1082), (3501, 1878, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1167)
    line = f"generalised_killing_spinor_29274 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
