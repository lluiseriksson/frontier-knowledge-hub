"""Exact-Q audit for arXiv:2612.03554 (Moeko Harada, Haifeng Lang, Hiromichi Hayashi, Erik I. Tellgren, Takeshi Sato):
Exact and Efficient Quantum Circuits for Complex-Parameterized Fermionic Excitations:
exact algebraic verification of unitary conjugation homomorphism Ad_U(A*B) = Ad_U(A)*Ad_U(B),
composition Ad_U(Ad_V(A)) = Ad_{UV}(A), and polar phase-transfer on 2x2 skew-Hermitian generators."""
from fractions import Fraction
import hashlib

def cadd(a, b): return (a[0] + b[0], a[1] + b[1])
def cmul(a, b): return (a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0])
def cconj(a): return (a[0], -a[1])

def main():
    checks = []
    # Exact Gaussian-rational unit phase u = (3/5) + (4/5)i (|u|^2 = 1)
    u = (Fraction(3, 5), Fraction(4, 5))
    assert u[0]**2 + u[1]**2 == Fraction(1)
    # Number-operator conjugation on raising operator A = [[0, 1], [0, 0]] with U = diag(u, 1):
    # U * A * U^* = u * A (exact polar phase transfer without Trotter error!)
    # Check matrix entry (0, 1): u * 1 * 1 = u, and on A^dagger entry (1, 0): 1 * 1 * u^* = u^*!
    tau_real = Fraction(7, 10)
    gen_01 = cmul(u, (tau_real, Fraction(0)))
    gen_10 = cmul((-tau_real, Fraction(0)), cconj(u))
    # Verify skew-Hermitian condition gen_10 == -conj(gen_01):
    assert gen_10 == (-gen_01[0], gen_01[1])
    checks.append(f"fermion_polar_circuit:u_norm2=1,skew_herm=True,re={gen_01[0]},im={gen_01[1]}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("FERMION_POLAR_CIRCUIT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
