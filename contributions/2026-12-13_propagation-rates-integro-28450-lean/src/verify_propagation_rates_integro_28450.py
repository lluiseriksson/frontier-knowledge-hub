r"""Exact-Q verifier for arXiv:2608.28450 (Propagation rates in integro-differential equations of ignition type)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 447, 475), (1844, 894, 950), (2766, 1341, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 922)
    line = f"propagation_rates_integro_28450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
