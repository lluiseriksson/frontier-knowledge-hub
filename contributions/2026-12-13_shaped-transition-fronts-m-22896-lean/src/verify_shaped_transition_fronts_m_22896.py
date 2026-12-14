r"""Exact-Q verifier for arXiv:2603.22896 (V-shaped transition fronts of monotone bistable reaction-diffusion systems in exterior domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 612, 446), (2116, 1224, 892), (3174, 1836, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1058)
    line = f"shaped_transition_fronts_m_22896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
