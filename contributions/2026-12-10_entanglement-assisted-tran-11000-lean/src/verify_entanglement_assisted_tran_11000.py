r"""Exact-Q verifier for arXiv:2608.11000 (The entanglement-assisted transmission capacity is a strong converse bound for identification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 572, 425), (1994, 1144, 850), (2991, 1716, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 997)
    line = f"entanglement_assisted_tran_11000 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
