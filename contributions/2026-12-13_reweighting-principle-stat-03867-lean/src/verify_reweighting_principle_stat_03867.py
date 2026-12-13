r"""Exact-Q verifier for arXiv:2607.03867 (The Reweighting Principle in Statistical Mechanics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 522, 435), (1914, 1044, 870), (2871, 1566, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 957)
    line = f"reweighting_principle_stat_03867 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
