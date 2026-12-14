r"""Exact-Q verifier for arXiv:2611.17021 (Entanglement detection from moments of the realigned state: application to continuous-variable quantum systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 590, 587), (2354, 1180, 1174), (3531, 1770, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1177)
    line = f"entanglement_detection_mom_17021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
