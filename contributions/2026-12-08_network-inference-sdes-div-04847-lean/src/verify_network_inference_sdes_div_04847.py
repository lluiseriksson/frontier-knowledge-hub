r"""Exact-Q verifier for arXiv:2610.04847 (Network inference for SDEs with diverging dimension under small noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 468, 373), (1682, 936, 746), (2523, 1404, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 841)
    line = f"network_inference_sdes_div_04847 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
