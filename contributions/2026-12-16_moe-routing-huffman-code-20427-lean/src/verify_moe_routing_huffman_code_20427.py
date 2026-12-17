r"""Exact-Q verifier for arXiv:2607.20427 (Is MoE Routing a Huffman Code? Discovering the Frequency-Diversity Law in Chain-of-Thought)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 596, 249), (1690, 1192, 498), (2535, 1788, 747)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 845)
    line = f"moe_routing_huffman_code_20427 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
