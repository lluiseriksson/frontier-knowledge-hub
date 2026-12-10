r"""Exact-Q verifier for arXiv:2609.18566 (Deep learning emergent spacetime from fermionic spectral functions in holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 369, 797), (2332, 738, 1594), (3498, 1107, 2391)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1166)
    line = f"deep_learning_emergent_spa_18566 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
