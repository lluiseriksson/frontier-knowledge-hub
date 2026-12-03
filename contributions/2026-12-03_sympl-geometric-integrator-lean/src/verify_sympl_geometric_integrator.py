"""Exact-Q audit for arXiv:2612.02781 (Vaibhav Mehta, Idhant Gode, Justin Hsu):
SymPL program logic for geometric numerical integrators:
exact symplecticity (det J = 1) of symplectic Euler / Stormer-Verlet steps
and exact shadow-Hamiltonian conservation H_mod(q, p) = p^2 + k*q^2 - h*k*q*p."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Linear oscillator q' = q + h*p', p' = p - h*k*q (symplectic Euler)
    # Exact modified shadow Hamiltonian: H_mod(q, p) = p^2 + k*q^2 - h*k*q*p!
    h, k = Fraction(1, 3), Fraction(2, 1)
    q, p = Fraction(3, 2), Fraction(-1, 2)
    def H_mod(qq, pp): return pp**2 + k * qq**2 - h * k * qq * pp
    h0 = H_mod(q, p)
    for _ in range(10):
        p_new = p - h * k * q
        q_new = q + h * p_new
        q, p = q_new, p_new
        assert H_mod(q, p) == h0
    # Jacobian of 1 step: J = [[1 - h^2*k, h], [-h*k, 1]] -> det(J) = 1 - h^2*k + h^2*k = 1!
    det_J = (1 - h**2 * k) * 1 - h * (-h * k)
    assert det_J == 1
    checks.append(f"symplectic_euler:detJ={det_J},10steps_Hmod={h0}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SYMPL_GEOMETRIC_INTEGRATOR:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
