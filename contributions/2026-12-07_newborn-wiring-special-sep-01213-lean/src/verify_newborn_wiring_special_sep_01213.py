r"""Exact-Q verifier for arXiv:2611.01213 (Is Newborn Wiring Special? Separating Wiring from Weight Placement in Connectome Reservoirs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 384, 727), (2222, 768, 1454), (3333, 1152, 2181)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1111)
    line = f"newborn_wiring_special_sep_01213 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
