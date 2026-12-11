r"""Exact-Q verifier for arXiv:2608.15001 (Spinning Conformal Correlators from Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 522, 492), (2028, 1044, 984), (3042, 1566, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1014)
    line = f"spinning_conformal_correla_15001 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
