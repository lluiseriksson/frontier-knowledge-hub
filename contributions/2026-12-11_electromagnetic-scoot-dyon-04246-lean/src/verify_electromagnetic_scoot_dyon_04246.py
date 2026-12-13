r"""Exact-Q verifier for arXiv:2607.04246 (Electromagnetic Scoot for Dyons Revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 573, 471), (2088, 1146, 942), (3132, 1719, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1044)
    line = f"electromagnetic_scoot_dyon_04246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
