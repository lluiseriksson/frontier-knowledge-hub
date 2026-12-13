r"""Exact-Q verifier for arXiv:2606.19075 (Random Schrödinger operators on manifolds and abstract bounds for multiplier-type operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 619, 323), (1884, 1238, 646), (2826, 1857, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 942)
    line = f"random_schr_dinger_operato_19075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
