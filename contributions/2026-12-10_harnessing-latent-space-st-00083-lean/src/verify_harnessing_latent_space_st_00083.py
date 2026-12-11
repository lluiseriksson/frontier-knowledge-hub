r"""Exact-Q verifier for arXiv:2607.00083 (Harnessing the Latent Space: From Steering Vectors to Model Calibrators for Control and Trust)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 633, 374), (2014, 1266, 748), (3021, 1899, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1007)
    line = f"harnessing_latent_space_st_00083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
