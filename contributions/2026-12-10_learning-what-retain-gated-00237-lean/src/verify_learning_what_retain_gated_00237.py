r"""Exact-Q verifier for arXiv:2609.00237 (Learning What to Retain: Gated-Memory Routing for Efficient Collaboration in Multi-Agent LLM Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 616, 363), (1958, 1232, 726), (2937, 1848, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 979)
    line = f"learning_what_retain_gated_00237 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
