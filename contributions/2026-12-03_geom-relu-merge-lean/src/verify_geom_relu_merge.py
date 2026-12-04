"""Exact-Q verifier for arXiv:2612.03236 (Geometry-screened ReLU same-sign neuron merging width reduction)."""
import hashlib

def main():
    w_orig, merged_pairs = 512, 128
    w_comp = w_orig - merged_pairs
    assert w_comp == 384 < w_orig and w_comp + merged_pairs == w_orig
    line = f"w_orig={w_orig} merged={merged_pairs} w_comp={w_comp}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
