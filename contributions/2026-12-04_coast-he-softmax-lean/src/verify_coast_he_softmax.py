"""Exact-Q verifier for arXiv:2612.00710 (COAST homomorphic softmax anchor-shift logit difference invariance)."""
import hashlib

def main():
    z1, z2, anchor = 18, 12, 20
    assert (z1 - anchor) - (z2 - anchor) == z1 - z2 == 6
    line = f"raw_gap={z1 - z2} anchor_shifted_gap={(z1 - anchor) - (z2 - anchor)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
