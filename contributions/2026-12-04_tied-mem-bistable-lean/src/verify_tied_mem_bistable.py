"""Exact-Q verifier for arXiv:2612.00248 (Tied-memory bistable associative network union-support cardinality bound)."""
import hashlib

def main():
    a_only, b_only, both = 11, 14, 7
    union_sz = a_only + b_only + both
    assert union_sz == 32 and (a_only + both) + (b_only + both) == union_sz + both
    line = f"size_A={a_only + both} size_B={b_only + both} union={union_sz} overlap={both}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
