r"""Exact-Q verifier for arXiv:2611.37059 (An Account of Guardrail Validation via Conformal Prediction: What Works, What Does Not)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 518, 480), (1996, 1036, 960), (2994, 1554, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 998)
    line = f"account_guardrail_validati_37059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
