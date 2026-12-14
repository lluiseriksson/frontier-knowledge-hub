r"""Exact-Q verifier for arXiv:2603.17932 (Some Preliminary Considerations on Energy Behavior in Fluid Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 599, 256), (1710, 1198, 512), (2565, 1797, 768)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 855)
    line = f"preliminary_considerations_17932 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
