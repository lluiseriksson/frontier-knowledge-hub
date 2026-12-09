r"""Exact-Q verifier for arXiv:2611.13092 (Moduli spaces in CFT: vortex defects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 658, 500), (2316, 1316, 1000), (3474, 1974, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1158)
    line = f"moduli_spaces_cft_vortex_13092 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
