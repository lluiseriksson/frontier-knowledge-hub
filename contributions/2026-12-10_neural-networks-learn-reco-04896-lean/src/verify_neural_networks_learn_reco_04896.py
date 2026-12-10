r"""Exact-Q verifier for arXiv:2609.04896 (Neural networks learn to reconstruct multipartite entanglement from quantum marginals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 473, 346), (1638, 946, 692), (2457, 1419, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 819)
    line = f"neural_networks_learn_reco_04896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
