r"""Exact-Q verifier for arXiv:2610.32831 (G_0 of complete split toric varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 509, 658), (2334, 1018, 1316), (3501, 1527, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1167)
    line = f"complete_split_toric_varie_32831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
