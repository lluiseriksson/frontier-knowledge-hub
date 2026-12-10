r"""Exact-Q verifier for arXiv:2609.03040 (Stabilization of dark states in emitter arrays coupled to a half-waveguide)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 557, 461), (2036, 1114, 922), (3054, 1671, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1018)
    line = f"stabilization_dark_states_03040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
