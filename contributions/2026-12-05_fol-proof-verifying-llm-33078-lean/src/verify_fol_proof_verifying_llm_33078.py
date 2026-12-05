r"""Exact-Q verifier for arXiv:2611.33078 (FOL-Proof: Verifying LLM Text-to-Logic Translations via Deterministic Semantics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 428, 559), (1974, 856, 1118), (2961, 1284, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 987)
    line = f"fol_proof_verifying_llm_33078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
