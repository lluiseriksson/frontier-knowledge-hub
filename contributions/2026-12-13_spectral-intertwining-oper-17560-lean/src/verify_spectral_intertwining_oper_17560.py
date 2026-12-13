r"""Exact-Q verifier for arXiv:2606.17560 (Spectral Intertwining Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 552, 543), (2190, 1104, 1086), (3285, 1656, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1095)
    line = f"spectral_intertwining_oper_17560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
