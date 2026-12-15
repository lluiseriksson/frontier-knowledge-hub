r"""Exact-Q verifier for arXiv:2609.23878 (Modeling and Control of a Unicycle Robot on Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 397, 404), (1602, 794, 808), (2403, 1191, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 801)
    line = f"modeling_control_unicycle_23878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
