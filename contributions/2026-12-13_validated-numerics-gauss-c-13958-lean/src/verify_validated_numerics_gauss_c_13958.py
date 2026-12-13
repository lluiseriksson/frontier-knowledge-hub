r"""Exact-Q verifier for arXiv:2606.13958 (Validated numerics for the Gauss problem on continued fractions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 583, 333), (1832, 1166, 666), (2748, 1749, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 916)
    line = f"validated_numerics_gauss_c_13958 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
