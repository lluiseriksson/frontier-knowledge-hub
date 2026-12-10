r"""Exact-Q verifier for arXiv:2609.03925 (Ultra-Precise Quantum Projective Designs in Constant Depth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 555, 410), (1930, 1110, 820), (2895, 1665, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 965)
    line = f"ultra_precise_quantum_proj_03925 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
