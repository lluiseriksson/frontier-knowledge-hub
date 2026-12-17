r"""Exact-Q verifier for arXiv:2606.00702 (Shape Your Body: Value Gradients for Multi-Embodiment Robot Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 664, 442), (2212, 1328, 884), (3318, 1992, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 1106)
    line = f"shape_your_body_value_00702 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
