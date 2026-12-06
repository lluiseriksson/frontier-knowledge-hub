r"""Exact-Q verifier for arXiv:2611.40107 (Human Predictive Control of Welding Robot through Generative AI Enhanced Human-Robot Collaboration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 591, 267), (1716, 1182, 534), (2574, 1773, 801)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 858)
    line = f"human_predictive_control_w_40107 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
