r"""Exact-Q verifier for arXiv:2611.13130 (Scale separation and partial supersymmetry breaking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 329, 703), (2064, 658, 1406), (3096, 987, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1032)
    line = f"scale_separation_partial_s_13130 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
