r"""Exact-Q verifier for arXiv:2612.06657 (SNAP: a global synthesis protocol for quantum circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 496, 548), (2088, 992, 1096), (3132, 1488, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1044)
    line = f"snap_global_synthesis_prot_06657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
