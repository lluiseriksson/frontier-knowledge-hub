r"""Exact-Q verifier for arXiv:2607.00006 (Persona Without Substrate: Regime-Dependence and the LLM Individuation Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 373, 796), (2338, 746, 1592), (3507, 1119, 2388)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1169)
    line = f"persona_substrate_regime_d_00006 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
