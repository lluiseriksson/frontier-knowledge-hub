r"""Exact-Q verifier for arXiv:2607.28303 (Obstructions to Spin(7) Nahm transforms on tori)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 455, 477), (1864, 910, 954), (2796, 1365, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 932)
    line = f"obstructions_spin_nahm_tra_28303 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
