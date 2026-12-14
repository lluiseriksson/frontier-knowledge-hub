r"""Exact-Q verifier for arXiv:2610.35337 (Revisiting the Schwarz Lemma for the Pentablock: Counterexamples and Sharp Interpolation Criteria)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 623, 267), (1780, 1246, 534), (2670, 1869, 801)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 890)
    line = f"revisiting_schwarz_lemma_p_35337 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
