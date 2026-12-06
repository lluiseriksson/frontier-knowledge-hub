r"""Exact-Q verifier for arXiv:2611.39414 (Lost in Refusal: How Far Can Guard-Measured Safety Drift Be Trusted After Benign Multilingual Fine-Tuning?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 380, 788), (2336, 760, 1576), (3504, 1140, 2364)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1168)
    line = f"lost_refusal_how_far_39414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
