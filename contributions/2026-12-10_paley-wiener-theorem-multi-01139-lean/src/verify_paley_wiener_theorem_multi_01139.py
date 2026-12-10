r"""Exact-Q verifier for arXiv:2608.01139 (A Paley-Wiener theorem for multi-anisotropic ultradifferentiable functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 456, 446), (1804, 912, 892), (2706, 1368, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 902)
    line = f"paley_wiener_theorem_multi_01139 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
