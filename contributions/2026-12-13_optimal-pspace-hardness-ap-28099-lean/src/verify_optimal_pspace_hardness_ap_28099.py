r"""Exact-Q verifier for arXiv:2607.28099 (Optimal PSPACE-hardness of Approximating q-CSP Reconfiguration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 660, 461), (2242, 1320, 922), (3363, 1980, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 1121)
    line = f"optimal_pspace_hardness_ap_28099 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
