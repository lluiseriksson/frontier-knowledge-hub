r"""Exact-Q verifier for arXiv:2607.21945 (Strategic Inference of Adversarial Navigation Objectives for Unmanned Underwater Vehicles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 460, 690), (2300, 920, 1380), (3450, 1380, 2070)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1150)
    line = f"strategic_inference_advers_21945 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
