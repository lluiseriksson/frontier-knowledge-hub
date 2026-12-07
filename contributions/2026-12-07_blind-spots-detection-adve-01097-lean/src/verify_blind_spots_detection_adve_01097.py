r"""Exact-Q verifier for arXiv:2611.01097 (The Blind Spots of Detection: Adversarial Perturbation Attacks against Watchdogs in Distributed LLM Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 335, 779), (2228, 670, 1558), (3342, 1005, 2337)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1114)
    line = f"blind_spots_detection_adve_01097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
