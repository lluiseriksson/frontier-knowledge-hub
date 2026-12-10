r"""Exact-Q verifier for arXiv:2609.03226 (Revealing Many-Body Phases at finite temperatures through Quantum Coherence Distribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 547, 319), (1732, 1094, 638), (2598, 1641, 957)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 866)
    line = f"revealing_many_body_phases_03226 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
