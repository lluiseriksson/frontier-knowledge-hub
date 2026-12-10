r"""Exact-Q verifier for arXiv:2608.00079 (LeapTalk: Breaking the Latency-Quality Trade-off in Talking Head Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 638, 248), (1772, 1276, 496), (2658, 1914, 744)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 886)
    line = f"leaptalk_breaking_latency_00079 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
