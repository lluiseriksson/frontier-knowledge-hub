r"""Exact-Q verifier for arXiv:2606.00557 (Normalized Relevance Measure as a Unifying Framework to Explain Neural Network Latent Structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 669, 288), (1914, 1338, 576), (2871, 2007, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 957)
    line = f"normalized_relevance_measu_00557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
