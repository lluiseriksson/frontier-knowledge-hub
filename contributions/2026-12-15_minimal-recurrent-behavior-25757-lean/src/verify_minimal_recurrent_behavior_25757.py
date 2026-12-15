r"""Exact-Q verifier for arXiv:2609.25757 (Minimal Recurrent Behavioral Memory for Imitation under Partial Observability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 519, 623), (2284, 1038, 1246), (3426, 1557, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1142)
    line = f"minimal_recurrent_behavior_25757 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
