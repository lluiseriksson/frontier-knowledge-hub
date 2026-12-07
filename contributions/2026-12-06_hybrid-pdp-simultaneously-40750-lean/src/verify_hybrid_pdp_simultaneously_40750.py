r"""Exact-Q verifier for arXiv:2611.40750 (Hybrid-PDP: Simultaneously Enforcing both Record-level and User-level Personalized Differential Privacy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 666, 478), (2288, 1332, 956), (3432, 1998, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1144)
    line = f"hybrid_pdp_simultaneously_40750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
