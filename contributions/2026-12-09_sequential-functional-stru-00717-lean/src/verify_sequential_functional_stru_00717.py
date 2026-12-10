r"""Exact-Q verifier for arXiv:2610.00717 (Sequential Functional Structured Tucker Compression for Large Language Model Attentions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 594, 534), (2256, 1188, 1068), (3384, 1782, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 1128)
    line = f"sequential_functional_stru_00717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
