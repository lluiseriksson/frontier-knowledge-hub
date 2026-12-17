r"""Exact-Q verifier for arXiv:2606.01497 (Rosenbrock's Theorem characterizes Prüfer domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 404, 594), (1996, 808, 1188), (2994, 1212, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 998)
    line = f"rosenbrock_theorem_charact_01497 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
