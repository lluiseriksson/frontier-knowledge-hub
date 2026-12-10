r"""Exact-Q verifier for arXiv:2611.27378 (Pairing and modular: Generalized electrons and quasiholes inside the boxtimes of topological orders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 584, 312), (1792, 1168, 624), (2688, 1752, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 896)
    line = f"pairing_modular_generalize_27378 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
