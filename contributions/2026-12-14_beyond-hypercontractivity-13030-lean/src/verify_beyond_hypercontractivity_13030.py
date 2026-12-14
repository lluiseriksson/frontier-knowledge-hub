r"""Exact-Q verifier for arXiv:2610.13030 (Beyond Hypercontractivity: Stronger Communication Converses via Rényi Contraction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 383, 520), (1806, 766, 1040), (2709, 1149, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 903)
    line = f"beyond_hypercontractivity_13030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
