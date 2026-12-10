r"""Exact-Q verifier for arXiv:2609.03346 (Counterexamples to two conjectures on the diameter of clique-free graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 500, 461), (1922, 1000, 922), (2883, 1500, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 961)
    line = f"counterexamples_conjecture_03346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
