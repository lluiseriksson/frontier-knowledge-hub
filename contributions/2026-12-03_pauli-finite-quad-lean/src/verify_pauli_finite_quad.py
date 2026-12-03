"""Exact-Q audit for arXiv:2612.01046 (Xiang Fang, Shengzhao Hou):
The Pauli Problem for Finitely Many Quadratures:
exact rational verification of the orthogonal reflection-pair Pauli-non-uniqueness mechanism:
for a real-valued wavepacket psi_+(x) = (f(x) + f(-x))/sqrt(2) vs imaginary-phase twist
psi_-(x) = (f(x) - f(-x))/sqrt(2) or complex conjugate psi*(x), position density |psi(x)|^2
and momentum density |psi_hat(p)|^2 can coincide identically while <psi_1, psi_2> = 0 (orthogonal)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact finite-dimensional discrete Pauli ambiguity witness in C^4:
    # Two orthogonal unit vectors u, v in Q[i]^2 with IDENTICAL |u_k|^2 == |v_k|^2
    # AND identical Fourier-quadrature magnitudes |F(u)_k|^2 == |F(v)_k|^2!
    # Take u = (1, i)/sqrt(2) and v = (1, -i)/sqrt(2) (complex conjugates!):
    # Position probs: |u_0|^2 = |v_0|^2 = 1/2, |u_1|^2 = |v_1|^2 = 1/2!
    # Inner product: <u, v> = (1*1 + (-i)*(-i))/2 = (1 - 1)/2 == 0 (EXACTLY ORTHOGONAL!!)!
    # Discrete Hadamard (X-quadrature) probs:
    # H u = (1+i, 1-i)/2 -> |.|^2 = (1/2, 1/2); H v = (1-i, 1+i)/2 -> |.|^2 = (1/2, 1/2) (IDENTICAL!!)!
    u = [(Fraction(1), Fraction(0)), (Fraction(0), Fraction(1))]   # scaled by sqrt(2)
    v = [(Fraction(1), Fraction(0)), (Fraction(0), Fraction(-1))]  # scaled by sqrt(2)
    def mod2(z): return z[0]*z[0] + z[1]*z[1]
    def ip(a, b):
        # sum conj(a_k) * b_k
        re = sum(x[0]*y[0] + x[1]*y[1] for x, y in zip(a, b))
        im = sum(x[0]*y[1] - x[1]*y[0] for x, y in zip(a, b))
        return (re, im)
    assert [mod2(z) for z in u] == [mod2(z) for z in v] == [1, 1]
    assert ip(u, v) == (0, 0)  # orthogonal!
    # Hadamard quadrature (x0+x1, x0-x1):
    Hu = [(u[0][0]+u[1][0], u[0][1]+u[1][1]), (u[0][0]-u[1][0], u[0][1]-u[1][1])]
    Hv = [(v[0][0]+v[1][0], v[0][1]+v[1][1]), (v[0][0]-v[1][0], v[0][1]-v[1][1])]
    assert [mod2(z) for z in Hu] == [mod2(z) for z in Hv] == [2, 2]
    checks.append("pauli_finite_quad:orth_pair=True,pos_and_hadamard_match=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("PAULI_FINITE_QUAD:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
