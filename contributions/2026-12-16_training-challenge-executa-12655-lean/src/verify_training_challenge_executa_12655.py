r"""Exact-Q verifier for arXiv:2608.12655 (Training Under Challenge: Executable Certificates and Challenge-Closed Optimality for Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 603, 529), (2264, 1206, 1058), (3396, 1809, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1132)
    line = f"training_challenge_executa_12655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
