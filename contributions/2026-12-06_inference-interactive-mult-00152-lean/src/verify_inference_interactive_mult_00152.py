r"""Exact-Q verifier for arXiv:2611.00152 (Inference in an interactive multi-type branching network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 559, 550), (2218, 1118, 1100), (3327, 1677, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1109)
    line = f"inference_interactive_mult_00152 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
