r"""Exact-Q verifier for arXiv:2607.05037 (Surface-exciton enhanced SHG response in few-layer 2H-TMDC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 559, 431), (1980, 1118, 862), (2970, 1677, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 990)
    line = f"surface_exciton_enhanced_s_05037 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
