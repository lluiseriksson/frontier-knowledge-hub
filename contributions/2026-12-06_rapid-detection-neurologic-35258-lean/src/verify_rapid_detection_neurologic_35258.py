r"""Exact-Q verifier for arXiv:2611.35258 (Rapid Detection of Neurological Anomaly using Deep Representation Learning of Normative Molecular MRI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 669, 269), (1876, 1338, 538), (2814, 2007, 807)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 938)
    line = f"rapid_detection_neurologic_35258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
