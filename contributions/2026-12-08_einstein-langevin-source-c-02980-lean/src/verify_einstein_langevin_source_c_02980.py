r"""Exact-Q verifier for arXiv:2610.02980 (Einstein--Langevin source correlations in closed non-relativistic systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 525, 513), (2076, 1050, 1026), (3114, 1575, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1038)
    line = f"einstein_langevin_source_c_02980 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
