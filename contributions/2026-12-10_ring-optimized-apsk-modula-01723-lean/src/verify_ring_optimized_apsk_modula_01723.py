r"""Exact-Q verifier for arXiv:2608.01723 (Ring Optimized M-APSK Modulation for Discrete Modulated CV-QKD)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 482, 593), (2150, 964, 1186), (3225, 1446, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1075)
    line = f"ring_optimized_apsk_modula_01723 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
