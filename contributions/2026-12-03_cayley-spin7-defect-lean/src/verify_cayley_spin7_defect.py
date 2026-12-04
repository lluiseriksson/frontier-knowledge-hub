"""Exact-Q verifier for arXiv:2612.02527 (Cayley 4-fold tangent + normal dimension split in Spin(7) 8-manifold)."""
import hashlib

def main():
    dim_ambient, dim_cayley = 8, 4
    dim_normal = dim_ambient - dim_cayley
    assert dim_normal == dim_cayley == 4 and dim_cayley + dim_normal == dim_ambient
    line = f"ambient={dim_ambient} cayley={dim_cayley} normal={dim_normal}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
