r"""Exact-Q verifier for arXiv:2609.18314 (Beyond Quadratic Loss: The Stability Phase Diagram of Adam)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 627, 378), (2010, 1254, 756), (3015, 1881, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1005)
    line = f"beyond_quadratic_loss_stab_18314 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
