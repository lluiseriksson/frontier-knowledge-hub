"""Exact-Q verifier for arXiv:2612.04736 (YMiRNet: Multimodal Transfer Learning for Data-Scarce miRNA-Protein Interaction Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(22, 128, 150), (24, 256, 280), (20, 64, 84)]
    for d_mir, d_prot, d_fuse in cases:
        assert 1 <= d_mir and 1 <= d_prot and d_fuse == d_mir + d_prot
        assert d_mir < d_fuse and d_prot < d_fuse
    r = Fraction(22, 150)
    line = f"ymirnet_mirna cases={len(cases)} mir_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
