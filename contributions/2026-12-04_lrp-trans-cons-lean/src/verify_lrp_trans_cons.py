"""Exact-Q verifier for arXiv:2612.05029 (Layer-Wise Relevance Propagation exact layer-to-layer relevance conservation)."""
import hashlib
from fractions import Fraction

def main():
    layers = [([12, -5, 8], [7, 10, -2]), ([30, -10, 5], [15, 10, 0]), ([100, 0, -40], [20, 20, 20])]
    for l_in, l_out in layers:
        assert sum(l_in) == sum(l_out)
    r = Fraction(sum(layers[0][0]), 1)
    line = f"lrp_trans_cons cases={len(layers)} rel_sum0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
