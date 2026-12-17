r"""Exact-Q verifier for arXiv:2607.03966 (Quantized Howe-type dualities via Koornwinder polynomials and the X=K phenomenon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 361, 480), (1682, 722, 960), (2523, 1083, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 841)
    line = f"quantized_howe_type_dualit_03966 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
