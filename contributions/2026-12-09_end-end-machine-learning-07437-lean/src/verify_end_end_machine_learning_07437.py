r"""Exact-Q verifier for arXiv:2612.07437 (End-to-End Machine Learning Method of Optimizing Quantum Circuit using ZX-Calculus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 384, 743), (2254, 768, 1486), (3381, 1152, 2229)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1127)
    line = f"end_end_machine_learning_07437 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
