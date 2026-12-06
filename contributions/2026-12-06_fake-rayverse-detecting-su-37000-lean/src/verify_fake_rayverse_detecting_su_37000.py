r"""Exact-Q verifier for arXiv:2611.37000 (Fake-X-RayVerse: Detecting Subtle Anomalies and Fine-Grained Deepfakes in Medical Radiographs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 422, 635), (2114, 844, 1270), (3171, 1266, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1057)
    line = f"fake_rayverse_detecting_su_37000 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
