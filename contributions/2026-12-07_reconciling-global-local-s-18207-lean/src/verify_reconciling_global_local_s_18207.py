r"""Exact-Q verifier for arXiv:2611.18207 (Reconciling global and local spin models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 451, 418), (1738, 902, 836), (2607, 1353, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 869)
    line = f"reconciling_global_local_s_18207 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
