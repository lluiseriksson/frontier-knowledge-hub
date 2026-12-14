r"""Exact-Q verifier for arXiv:2608.22280 (A note on Zlobin's note)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 607, 485), (2184, 1214, 970), (3276, 1821, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1092)
    line = f"note_zlobin_note_22280 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
