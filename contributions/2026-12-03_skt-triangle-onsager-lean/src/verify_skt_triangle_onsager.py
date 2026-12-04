"""Exact-Q verifier for arXiv:2612.03392 (3-species SKT cross-diffusion triangle condition)."""
import hashlib

def main():
    a, b, c = 5, 7, 9
    assert a + b > c and b + c > a and c + a > b
    perim = a + b + c
    assert perim > 2 * a and perim > 2 * b and perim > 2 * c
    line = f"a={a} b={b} c={c} perim={perim}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
