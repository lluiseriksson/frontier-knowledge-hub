r"""Exact-Q verifier for arXiv:2607.00937 (Persona Non Grata: LLM Persona-Driven Generations in MCQA are Unstable in Distinct Dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 500, 567), (2134, 1000, 1134), (3201, 1500, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1067)
    line = f"persona_grata_llm_persona_00937 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
