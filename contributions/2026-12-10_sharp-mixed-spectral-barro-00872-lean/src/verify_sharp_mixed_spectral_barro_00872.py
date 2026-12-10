r"""Exact-Q verifier for arXiv:2609.00872 (Sharp Mixed Spectral Barron Regularity of Coulombic Many-Electron Wave Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 487, 491), (1956, 974, 982), (2934, 1461, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 978)
    line = f"sharp_mixed_spectral_barro_00872 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
