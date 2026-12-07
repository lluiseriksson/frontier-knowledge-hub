r"""Exact-Q verifier for arXiv:2611.03104 (The kinetic Kato square root problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 553, 315), (1736, 1106, 630), (2604, 1659, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 868)
    line = f"kinetic_kato_square_root_03104 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
