"""Exact-Q verifier for arXiv:2612.00615 (Cross-lingual legal classification macro-vs-micro score rank reversal)."""
import hashlib

def main():
    a_big, a_small = 90, 40
    b_big, b_small = 75, 70
    assert a_big > b_big and a_big + a_small == 130 < 145 == b_big + b_small
    line = f"macro_a={a_big + a_small} macro_b={b_big + b_small}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
