"""Exact-Q verifier for arXiv:2612.04319 (Generative curriculum learning ordering weight shift)."""
import hashlib

def main():
    b1, b2, b3 = 10, 20, 40
    assert b1 + b2 + b3 == b3 + b2 + b1 == 70
    w_easy_first = 3 * b1 + 2 * b2 + 1 * b3
    w_hard_first = 3 * b3 + 2 * b2 + 1 * b1
    assert w_hard_first - w_easy_first == 2 * (b3 - b1) == 60
    line = f"tot=70 easy_first_w={w_easy_first} hard_first_w={w_hard_first} diff={w_hard_first - w_easy_first}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
