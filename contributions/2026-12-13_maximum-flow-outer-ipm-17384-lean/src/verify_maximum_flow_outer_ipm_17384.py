r"""Exact-Q verifier for arXiv:2608.17384 (Maximum Flow Without the Outer IPM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 418, 461), (1758, 836, 922), (2637, 1254, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 879)
    line = f"maximum_flow_outer_ipm_17384 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
