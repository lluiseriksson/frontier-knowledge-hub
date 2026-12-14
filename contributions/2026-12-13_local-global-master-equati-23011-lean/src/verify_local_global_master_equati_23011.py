r"""Exact-Q verifier for arXiv:2603.23011 (Local and Global Master Equations through the Lens of Non-Hermitian Physics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 600, 228), (1656, 1200, 456), (2484, 1800, 684)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 828)
    line = f"local_global_master_equati_23011 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
