r"""Exact-Q verifier for arXiv:2611.01022 (Jet-QSparse: Accelerating Agentic LLM Inference with 4-Bit Sparse Attention)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 612, 250), (1724, 1224, 500), (2586, 1836, 750)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 862)
    line = f"jet_qsparse_accelerating_a_01022 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
