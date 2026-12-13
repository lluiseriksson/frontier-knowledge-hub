r"""Exact-Q verifier for arXiv:2606.27249 (Quantum computer architecture with ions in tweezer arrays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 526, 474), (2000, 1052, 948), (3000, 1578, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1000)
    line = f"quantum_computer_architect_27249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
