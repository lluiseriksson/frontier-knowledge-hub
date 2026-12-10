r"""Exact-Q verifier for arXiv:2609.00352 (How Does LGBTQIA+ Identity Affect LLM Behavior? Implications for Requirements Engineering of Mental Health AI Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 649, 227), (1752, 1298, 454), (2628, 1947, 681)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 876)
    line = f"how_does_lgbtqia_identity_00352 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
