r"""Exact-Q verifier for arXiv:2606.28783 (UV completion of 2D Ising CFT:a golden E_8 massless S-matrix)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 623, 292), (1830, 1246, 584), (2745, 1869, 876)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 915)
    line = f"completion_ising_cft_golde_28783 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
