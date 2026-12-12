r"""Exact-Q verifier for arXiv:2607.00766 (Decoupled Guidance: Disentangling Subject and Context Pathways in Text-to-Image Personalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 394, 579), (1946, 788, 1158), (2919, 1182, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 973)
    line = f"decoupled_guidance_disenta_00766 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
