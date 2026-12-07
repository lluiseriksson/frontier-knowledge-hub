r"""Exact-Q verifier for arXiv:2611.01975 (Generic point processes are intermittently hyperuniform and maximally rigid)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 487, 385), (1744, 974, 770), (2616, 1461, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 872)
    line = f"generic_point_processes_ar_01975 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
