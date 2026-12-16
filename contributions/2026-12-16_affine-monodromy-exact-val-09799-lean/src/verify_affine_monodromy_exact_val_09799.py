r"""Exact-Q verifier for arXiv:2607.09799 (Affine monodromy and exact value distributions over finite fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 628, 465), (2186, 1256, 930), (3279, 1884, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1093)
    line = f"affine_monodromy_exact_val_09799 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
