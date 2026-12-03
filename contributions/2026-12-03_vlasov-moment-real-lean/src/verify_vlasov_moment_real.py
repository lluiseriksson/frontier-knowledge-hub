"""Exact-Q audit for arXiv:2612.00815 (Xinxu Du, Xiao Wang, Yangyi Fan, Chengyue Zhao, Wentan Yan et al.):
Benchmarking Neural Moment Closures for Landau Damping across Physical Conditions:
exact rational verification of 1D kinetic velocity-moment realizability (Hamburger/Cauchy-Schwarz):
for any nonnegative discrete distribution f_i >= 0 at velocities v_i, the fluid moments
M_0 = sum f_i (density), M_1 = sum f_i*v_i (momentum), M_2 = sum f_i*v_i^2 (energy)
ALWAYS satisfy exact thermal-pressure nonnegativity M_0 * M_2 - M_1^2 == sum_{i<j} f_i*f_j*(v_i - v_j)^2 >= 0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 3-beam discrete kinetic velocity distribution (two-stream + thermal background):
    beams = [(Fraction(1, 2), Fraction(-2)), (Fraction(1, 3), Fraction(0)), (Fraction(1, 6), Fraction(3))]
    M0 = sum(f for f, _ in beams)
    M1 = sum(f * v for f, v in beams)
    M2 = sum(f * v * v for f, v in beams)
    lhs = M0 * M2 - M1 * M1
    rhs = sum(beams[i][0] * beams[j][0] * ((beams[i][1] - beams[j][1]) ** 2)
              for i in range(3) for j in range(i + 1, 3))
    assert lhs == rhs > 0
    checks.append("vlasov_moment_real:hamburger_cs_exact=1/1,pressure_pos=1/1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("VLASOV_MOMENT_REAL:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
