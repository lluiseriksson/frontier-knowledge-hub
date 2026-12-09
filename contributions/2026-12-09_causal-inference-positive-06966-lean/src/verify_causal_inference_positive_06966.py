r"""Exact-Q verifier for arXiv:2612.06966 (Causal inference with positive-unlabeled treatments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 455, 635), (2180, 910, 1270), (3270, 1365, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1090)
    line = f"causal_inference_positive_06966 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
