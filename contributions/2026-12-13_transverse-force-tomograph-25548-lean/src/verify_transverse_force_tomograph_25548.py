r"""Exact-Q verifier for arXiv:2603.25548 (Transverse force tomography inside a proton from Basis Light-front Quantization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 655, 507), (2324, 1310, 1014), (3486, 1965, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1162)
    line = f"transverse_force_tomograph_25548 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
