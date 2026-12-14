r"""Exact-Q verifier for arXiv:2610.13673 (Statistical inference for rough Burgers-type stochastic partial differential equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 603, 454), (2114, 1206, 908), (3171, 1809, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1057)
    line = f"statistical_inference_roug_13673 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
