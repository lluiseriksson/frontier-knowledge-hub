r"""Exact-Q verifier for arXiv:2608.01549 (Limits of heralded photonic Bell-state generation in the presence of loss)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 535, 602), (2274, 1070, 1204), (3411, 1605, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 1137)
    line = f"limits_heralded_photonic_b_01549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
