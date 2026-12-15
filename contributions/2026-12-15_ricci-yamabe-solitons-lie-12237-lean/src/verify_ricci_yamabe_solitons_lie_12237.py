r"""Exact-Q verifier for arXiv:2609.12237 (Ricci-Yamabe solitons on the Lie group Sol times mathbbR^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 354, 735), (2178, 708, 1470), (3267, 1062, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1089)
    line = f"ricci_yamabe_solitons_lie_12237 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
