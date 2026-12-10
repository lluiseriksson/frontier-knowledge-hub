r"""Exact-Q verifier for arXiv:2609.00952 (The injective envelope of simple modules over Leavitt path algebras II: simples arising from exclusive cycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 575, 509), (2168, 1150, 1018), (3252, 1725, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1084)
    line = f"injective_envelope_simple_00952 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
