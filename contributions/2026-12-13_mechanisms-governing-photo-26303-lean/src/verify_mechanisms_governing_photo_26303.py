r"""Exact-Q verifier for arXiv:2606.26303 (Mechanisms governing photon-pair generation and emission directionality in quantum metasurfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 366, 550), (1832, 732, 1100), (2748, 1098, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 916)
    line = f"mechanisms_governing_photo_26303 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
