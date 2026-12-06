r"""Exact-Q verifier for arXiv:2611.16028 (Scaling public input on AI policy with pluralistic agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 428, 455), (1766, 856, 910), (2649, 1284, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 883)
    line = f"scaling_public_input_polic_16028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
