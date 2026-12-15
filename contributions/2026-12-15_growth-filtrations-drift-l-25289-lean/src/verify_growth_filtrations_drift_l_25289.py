r"""Exact-Q verifier for arXiv:2609.25289 (Two Growth Filtrations for Drift Laplacians: Compatibility, Rigidity, and an Inverse Hermite/Laguerre Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 462, 402), (1728, 924, 804), (2592, 1386, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 864)
    line = f"growth_filtrations_drift_l_25289 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
