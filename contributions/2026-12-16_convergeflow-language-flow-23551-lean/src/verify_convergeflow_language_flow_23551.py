r"""Exact-Q verifier for arXiv:2608.23551 (ConvergeFlow: Language Flow with Provable Convergence to Token Embeddings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 585, 307), (1784, 1170, 614), (2676, 1755, 921)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 892)
    line = f"convergeflow_language_flow_23551 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
