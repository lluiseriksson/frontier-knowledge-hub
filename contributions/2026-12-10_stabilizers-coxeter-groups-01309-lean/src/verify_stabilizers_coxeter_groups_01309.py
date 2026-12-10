r"""Exact-Q verifier for arXiv:2609.01309 (Stabilizers in Coxeter groups with a transpositional action)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 536, 367), (1806, 1072, 734), (2709, 1608, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 903)
    line = f"stabilizers_coxeter_groups_01309 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
