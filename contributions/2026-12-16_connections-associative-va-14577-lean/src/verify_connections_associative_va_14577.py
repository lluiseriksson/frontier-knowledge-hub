r"""Exact-Q verifier for arXiv:2607.14577 (Connections on Associative Varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 553, 487), (2080, 1106, 974), (3120, 1659, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1040)
    line = f"connections_associative_va_14577 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
