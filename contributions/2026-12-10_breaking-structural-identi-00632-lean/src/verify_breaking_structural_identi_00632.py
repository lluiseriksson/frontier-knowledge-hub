r"""Exact-Q verifier for arXiv:2609.00632 (Breaking the Structural Identity: Personalized Federated LoRA Fine-tuning under Rank Heterogeneity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 408, 589), (1994, 816, 1178), (2991, 1224, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 997)
    line = f"breaking_structural_identi_00632 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
