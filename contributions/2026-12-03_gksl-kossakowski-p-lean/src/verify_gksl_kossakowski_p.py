"""Exact-Q verifier for arXiv:2612.00808 (GKSL 2x2 Kossakowski matrix exact Sylvester PSD identity)."""
import hashlib

def main():
    a, b, d = 5, 3, 4
    assert a >= 0 and d >= 0 and a * d - b * b == 11 >= 0
    for x, y in [(2, -3), (-4, 5), (7, 1)]:
        qf = a * x * x + 2 * b * x * y + d * y * y
        assert a * qf == (a * x + b * y) ** 2 + (a * d - b * b) * y * y
        assert qf >= 0
    line = f"a={a} b={b} d={d} det={a*d - b*b} kossakowski_psd=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
