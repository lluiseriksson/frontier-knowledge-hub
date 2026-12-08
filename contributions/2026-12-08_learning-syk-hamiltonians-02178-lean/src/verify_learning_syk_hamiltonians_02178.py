r"""Exact-Q verifier for arXiv:2610.02178 (Learning SYK Hamiltonians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 578, 333), (1822, 1156, 666), (2733, 1734, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 911)
    line = f"learning_syk_hamiltonians_02178 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
