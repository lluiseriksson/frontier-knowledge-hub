"""Exact-Q verifier for arXiv:2612.03805 (Network shock transmission factor linearity)."""
import hashlib

def main():
    # Two-node transmission y_i = a_{i1} e_1 + a_{i2} e_2
    a11, a12 = 3, 2
    e1, e2, d1, d2 = 4, -1, 2, 5
    lhs = a11 * (e1 + d1) + a12 * (e2 + d2)
    rhs = (a11 * e1 + a12 * e2) + (a11 * d1 + a12 * d2)
    assert lhs == rhs == 26
    line = f"transmission_superposition={lhs}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
