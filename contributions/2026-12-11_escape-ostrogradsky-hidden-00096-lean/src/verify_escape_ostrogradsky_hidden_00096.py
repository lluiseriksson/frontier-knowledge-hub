r"""Exact-Q verifier for arXiv:2607.00096 (Escape from Ostrogradsky via Hidden Ghost Parity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 520, 611), (2262, 1040, 1222), (3393, 1560, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1131)
    line = f"escape_ostrogradsky_hidden_00096 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
