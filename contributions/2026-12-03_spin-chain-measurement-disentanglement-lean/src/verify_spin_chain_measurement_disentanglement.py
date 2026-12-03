"""Exact-Q verifier for 2-qubit Schmidt purity bounds, Heisenberg spectrum & projective disentanglement (arXiv:2612.04256)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Exact 2-qubit Schmidt purity Tr(rho_A^2) = p^2 + (1-p)^2 in [1/2, 1]
    pur_ok = True
    for num in range(0, 9):
        p = Fraction(num, 8)
        pur = p * p + (1 - p) * (1 - p)
        if not (Fraction(1, 2) <= pur <= Fraction(1) and 2 * pur - 1 == (2 * p - 1) ** 2):
            pur_ok = False
    ok &= pur_ok
    lines.append(f"schmidt_purity_bounds_grid={pur_ok}")

    # 2. Single-site projective measurement on Bell state |Phi+> = (|00> + |11>)/sqrt(2)
    # Pre-measurement: rho_A = diag(1/2, 1/2) -> purity = 1/2, linear entropy S_L = 1 - Tr(rho_A^2) = 1/2
    # Post-measurement (outcome 0 on qubit 1): |00> -> rho_A = diag(1, 0) -> purity = 1, S_L = 0
    pur_pre = Fraction(1, 2) ** 2 + Fraction(1, 2) ** 2
    pur_post = Fraction(1) ** 2 + Fraction(0) ** 2
    dis_ok = (pur_pre == Fraction(1, 2) and pur_post == Fraction(1) and pur_post - pur_pre == Fraction(1, 2))
    ok &= dis_ok
    lines.append(f"single_site_disentanglement: pre={pur_pre} post={pur_post} jump={pur_post - pur_pre} ok={dis_ok}")

    # 3. 2-site Heisenberg Hamiltonian H = X(x)X + Y(x)Y + Z(x)Z on {|00>, |01>, |10>, |11>}:
    # Matrix: [[1,0,0,0],[0,-1,2,0],[0,2,-1,0],[0,0,0,1]]
    H = [
        [Fraction(1), Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(-1), Fraction(2), Fraction(0)],
        [Fraction(0), Fraction(2), Fraction(-1), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(1)],
    ]
    tr_H = sum(H[i][i] for i in range(4))
    tr_H2 = sum(H[i][j] * H[j][i] for i in range(4) for j in range(4))
    # Verify exact singlet (0,1,-1,0) eigenvalue -3 and triplet (0,1,1,0) eigenvalue +1
    sing = [Fraction(0), Fraction(1), Fraction(-1), Fraction(0)]
    trip = [Fraction(0), Fraction(1), Fraction(1), Fraction(0)]
    hs = [sum(H[i][j] * sing[j] for j in range(4)) for i in range(4)]
    ht = [sum(H[i][j] * trip[j] for j in range(4)) for i in range(4)]
    heis_ok = (
        tr_H == 0 and tr_H2 == 12 and
        all(hs[i] == -3 * sing[i] for i in range(4)) and
        all(ht[i] == 1 * trip[i] for i in range(4))
    )
    ok &= heis_ok
    lines.append(f"heisenberg_2site: trH={tr_H} trH2={tr_H2} singlet_m3_triplet_p1={heis_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
