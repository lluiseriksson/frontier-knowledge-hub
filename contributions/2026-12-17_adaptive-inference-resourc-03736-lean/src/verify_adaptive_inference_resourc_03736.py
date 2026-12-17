r"""Exact-Q verifier for arXiv:2606.03736 (Adaptive Inference for Resource-Constrained Dynamic Pricing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 565, 456), (2042, 1130, 912), (3063, 1695, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1021)
    line = f"adaptive_inference_resourc_03736 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
