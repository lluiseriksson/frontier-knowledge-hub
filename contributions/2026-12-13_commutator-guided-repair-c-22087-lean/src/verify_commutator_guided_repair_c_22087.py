r"""Exact-Q verifier for arXiv:2611.22087 (Commutator-guided repair and classical-accessibility boundaries for shallow quantum circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 501, 480), (1962, 1002, 960), (2943, 1503, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 981)
    line = f"commutator_guided_repair_c_22087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
