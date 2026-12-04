"""Exact-Q verifier for arXiv:2612.02462 (SympNO alternating symplectic shear unit-determinant closure)."""
import hashlib

def main():
    # Composition of upper shear [[1, a], [0, 1]] and lower shear [[1, 0], [b, 1]] has det = (1 + a*b)*1 - a*b = 1
    for a, b in [(3, 5), (-4, 7), (11, -9)]:
        m00, m01, m10, m11 = 1 + a * b, a, b, 1
        det = m00 * m11 - m01 * m10
        assert det == 1
    line = "sympno_shear_composition_det=1"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
