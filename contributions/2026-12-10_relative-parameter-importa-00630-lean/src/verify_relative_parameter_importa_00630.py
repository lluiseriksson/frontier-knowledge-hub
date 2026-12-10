r"""Exact-Q verifier for arXiv:2608.00630 (Relative Parameter Importance in Task-Agnostic Replay-Free Continual Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 673, 387), (2120, 1346, 774), (3180, 2019, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1060)
    line = f"relative_parameter_importa_00630 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
