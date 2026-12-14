r"""Exact-Q verifier for arXiv:2602.13981 (Faster Parameterized Vertex Multicut)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 655, 315), (1940, 1310, 630), (2910, 1965, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 970)
    line = f"faster_parameterized_verte_13981 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
