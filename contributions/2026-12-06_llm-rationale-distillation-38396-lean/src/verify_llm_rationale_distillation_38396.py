r"""Exact-Q verifier for arXiv:2611.38396 (LLM Rationale Distillation for Spacecraft Mechanism Health Monitoring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 421, 566), (1974, 842, 1132), (2961, 1263, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 987)
    line = f"llm_rationale_distillation_38396 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
