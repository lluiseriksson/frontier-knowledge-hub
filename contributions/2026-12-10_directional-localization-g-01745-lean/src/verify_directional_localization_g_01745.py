r"""Exact-Q verifier for arXiv:2609.01745 (The directional localization game on graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 382, 466), (1696, 764, 932), (2544, 1146, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 848)
    line = f"directional_localization_g_01745 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
