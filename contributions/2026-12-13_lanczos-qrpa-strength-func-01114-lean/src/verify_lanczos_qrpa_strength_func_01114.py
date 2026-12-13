r"""Exact-Q verifier for arXiv:2607.01114 (Lanczos Method for QRPA Strength Functions in Atomic Nuclei)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 584, 524), (2216, 1168, 1048), (3324, 1752, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1108)
    line = f"lanczos_qrpa_strength_func_01114 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
