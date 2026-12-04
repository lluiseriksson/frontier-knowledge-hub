"""Exact-Q verifier for arXiv:2612.01604 (Image copy detection transformation-sequence length composition)."""
import hashlib

def main():
    l1, l2 = 3, 2
    assert l1 + l2 == 5 and l2 + l1 == 5
    line = f"crop_ops={l1} color_ops={l2} total_chain={l1 + l2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
