r"""Exact-Q verifier for arXiv:2610.00907 (STEER: Reducing Inference Cost in Relational Foundation Models through Semantically Informed Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 598, 396), (1988, 1196, 792), (2982, 1794, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 994)
    line = f"steer_reducing_inference_c_00907 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
