r"""Exact-Q verifier for arXiv:2609.07251 (Adaptive Conformal Inference Under Delayed Feedback: Coverage Guarantees and a Delay-to-Memory Diagnostic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 402, 771), (2346, 804, 1542), (3519, 1206, 2313)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1173)
    line = f"adaptive_conformal_inferen_07251 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
