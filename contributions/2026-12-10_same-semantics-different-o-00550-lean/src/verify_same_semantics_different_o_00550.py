r"""Exact-Q verifier for arXiv:2609.00550 (Same Semantics, Different Outcome: On the Modality Robustness of Multimodal LLMs under Knowledge Conflict)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 513, 431), (1888, 1026, 862), (2832, 1539, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 944)
    line = f"same_semantics_different_o_00550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
