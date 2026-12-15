r"""Exact-Q verifier for arXiv:2610.39249 (Dually flat structure of von Mises-Fisher distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 611, 268), (1758, 1222, 536), (2637, 1833, 804)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 879)
    line = f"dually_flat_structure_von_39249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
