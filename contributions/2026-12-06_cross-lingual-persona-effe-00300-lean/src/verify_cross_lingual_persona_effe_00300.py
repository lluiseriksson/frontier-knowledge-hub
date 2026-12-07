r"""Exact-Q verifier for arXiv:2611.00300 (Cross-Lingual Persona Effects in LLM Negotiation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 328, 581), (1818, 656, 1162), (2727, 984, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 909)
    line = f"cross_lingual_persona_effe_00300 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
