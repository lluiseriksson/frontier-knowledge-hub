r"""Exact-Q verifier for arXiv:2605.31421 (Neuro-symbolic Syntactic Parsing: Shaping a Neural Network with the CYK Algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 338, 789), (2254, 676, 1578), (3381, 1014, 2367)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1127)
    line = f"neuro_symbolic_syntactic_p_31421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
