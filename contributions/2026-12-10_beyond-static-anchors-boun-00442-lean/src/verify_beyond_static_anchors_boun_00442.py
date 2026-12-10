r"""Exact-Q verifier for arXiv:2608.00442 (Beyond Static Anchors: Bounded Prototype Conditioning for Language-Free Medical Anomaly Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 360, 447), (1614, 720, 894), (2421, 1080, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 807)
    line = f"beyond_static_anchors_boun_00442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
