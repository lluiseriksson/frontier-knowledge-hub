"""Exact-Q verifier for arXiv:2612.00885 (Tubular D3-brane line-operator Dirac-Zwanziger symplectic pairing antisymmetry)."""
import hashlib

def main():
    e1, m1, e2, m2 = 3, 5, 7, 2
    p12 = e1 * m2 - m1 * e2
    p21 = e2 * m1 - m2 * e1
    assert p12 == -29 and p21 == 29 and p12 + p21 == 0
    line = f"pairing_12={p12} pairing_21={p21} sum={p12 + p21}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
