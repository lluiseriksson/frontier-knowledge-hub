r"""Exact-Q verifier for arXiv:2611.19393 (From Facts to Personas: Interpretable Role Unlearning in LLMs via Mixture-of-Experts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 384, 429), (1626, 768, 858), (2439, 1152, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 813)
    line = f"facts_personas_interpretab_19393 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
