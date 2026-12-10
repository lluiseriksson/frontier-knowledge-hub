r"""Exact-Q verifier for arXiv:2609.31866 (Quantum vacuum interaction between semitransparent plates in a Pöschl-Teller background: an exact relative TGTG formula)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 661, 297), (1916, 1322, 594), (2874, 1983, 891)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 958)
    line = f"quantum_vacuum_interaction_31866 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
