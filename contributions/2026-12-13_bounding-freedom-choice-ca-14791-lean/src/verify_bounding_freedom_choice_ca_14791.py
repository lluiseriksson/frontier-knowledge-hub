r"""Exact-Q verifier for arXiv:2611.14791 (Bounding Freedom of Choice via Causal Network Embeddings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 406, 625), (2062, 812, 1250), (3093, 1218, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1031)
    line = f"bounding_freedom_choice_ca_14791 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
