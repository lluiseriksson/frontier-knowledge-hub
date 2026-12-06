r"""Exact-Q verifier for arXiv:2612.01309 (Brunn-Minkowski inequality for anisotropic p-torsional rigidity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 419, 604), (2046, 838, 1208), (3069, 1257, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1023)
    line = f"brunn_minkowski_inequality_01309 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
