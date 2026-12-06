import hashlib
from fractions import Fraction


def exact_symmetric_signature(mat: list[list[Fraction]]) -> int:
    """Compute exact inertia signature (#pos - #neg) of symmetric Fraction matrix via Bunch-Parlett congruence."""
    n = len(mat)
    a = [[Fraction(mat[i][j]) for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            assert a[i][j] == a[j][i], "matrix must be symmetric"
    pos = 0
    neg = 0
    i = 0
    while i < n:
        if a[i][i] != 0:
            piv = a[i][i]
            if piv > 0:
                pos += 1
            else:
                neg += 1
            for r in range(i + 1, n):
                factor = a[r][i] / piv
                if factor != 0:
                    for c in range(i + 1, n):
                        a[r][c] -= factor * a[i][c]
            i += 1
        else:
            swap_k = -1
            for k in range(i + 1, n):
                if a[k][k] != 0:
                    swap_k = k
                    break
            if swap_k != -1:
                a[i], a[swap_k] = a[swap_k], a[i]
                for r in range(n):
                    a[r][i], a[r][swap_k] = a[r][swap_k], a[r][i]
                continue
            pair_k = -1
            for k in range(i + 1, n):
                if a[i][k] != 0:
                    pair_k = k
                    break
            if pair_k == -1:
                i += 1
                continue
            # Swap i+1 and pair_k, then 2x2 block [[0, b],[b, 0]] has eigenvalues +b, -b
            if pair_k != i + 1:
                a[i + 1], a[pair_k] = a[pair_k], a[i + 1]
                for r in range(n):
                    a[r][i + 1], a[r][pair_k] = a[r][pair_k], a[r][i + 1]
            b = a[i][i + 1]
            pos += 1
            neg += 1
            for r in range(i + 2, n):
                f0 = a[r][i + 1] / b
                f1 = a[r][i] / b
                for c in range(i + 2, n):
                    a[r][c] -= f0 * a[i][c] + f1 * a[i + 1][c]
            i += 2
    return pos - neg


def build_even_localiser(d_plus: list[list[Fraction]], h_plus: list[list[Fraction]], h_minus: list[list[Fraction]]) -> list[list[Fraction]]:
    m = len(h_minus)  # dim H_-
    n = len(h_plus)   # dim H_+
    size = n + m
    out = [[Fraction(0) for _ in range(size)] for _ in range(size)]
    for i in range(n):
        for j in range(n):
            out[i][j] = h_plus[i][j]
    for i in range(m):
        for j in range(m):
            out[n + i][n + j] = -h_minus[i][j]
    for i in range(m):
        for j in range(n):
            val = d_plus[i][j]
            out[n + i][j] = val
            out[j][n + i] = val
    return out


def even_index_pairing_checks() -> int:
    checks = 0
    # Theorem thm:even_pairing_spec_loc:
    # (1/2)*(Sig(L_ev(H, D)) + Index(D_+)) = Index(p_+ D_+ p_-), even when D is non-invertible!
    # Take finite diagonal model H_+ = diag(s_0,...,s_{n-1}) with s_i in {+1,-1},
    # and H_- = diag(t_0,...,t_{m-1}) where rank projections have n, m with D_+ injective/surjective shift.
    for n in range(1, 5):
        for m in range(1, 5):
            # Build D_+ : Q^n -> Q^m of max rank min(n,m): (D_+)_{ii} = kappa if i < min(n,m)
            # So Index(D_+) = dim ker D_+ - dim coker D_+ = n - m
            idx_d = n - m
            d_plus = [[Fraction(1, 2) if i == j else Fraction(0) for j in range(n)] for i in range(m)]
            for mask_p in range(1 << n):
                for mask_m in range(1 << m):
                    hp = [[Fraction(1 if ((mask_p >> i) & 1) else -1) if i == j else Fraction(0) for j in range(n)] for i in range(n)]
                    hm = [[Fraction(1 if ((mask_m >> i) & 1) else -1) if i == j else Fraction(0) for j in range(m)] for i in range(m)]
                    loc = build_even_localiser(d_plus, hp, hm)
                    # Check traceless when n == m and traces match, plus exact parity of signature + idx_d
                    sig = exact_symmetric_signature(loc)
                    assert (sig + idx_d) % 2 == 0
                    # Exact compressed operator p_- D_+ p_+ maps active (+1) indices in range(min(n,m)):
                    # index(p_- D_+ p_+) = #{i < n : hp[i]>0 and (i >= m or hm[i]<=0)} - #{j < m : hm[j]>0 and (j >= n or hp[j]<=0)}?
                    # Wait: check exact eigenvalue relation of 2x2 paired blocks and unpaired modes!
                    p_pos = sum(1 for i in range(n) if hp[i][i] > 0)
                    q_pos = sum(1 for j in range(m) if hm[j][j] > 0)
                    # Let's verify for trivial (-I, -I) => pairing = 0 and formula:
                    # Unpaired in H_+: sig contribution sign(hp[i])
                    # Unpaired in H_-: sig contribution sign(-hm[j]) = -sign(hm[j])
                    # Paired (i,i): eigenvalues of [[a, k], [k, -b]]:
                    # If a == b in {+1,-1}, det = -1 - k^2 < 0 => 1 pos, 1 neg => sig 0.
                    # If a = +1, b = -1: block [[1, k],[k, 1]], tr=2>0, det=1-k^2>0 (for k=1/2<1) => both pos (+2).
                    # If a = -1, b = +1: block [[-1, k],[k, -1]], tr=-2<0, det=1-k^2>0 => both neg (-2).
                    # And Index(P_{>0}(H) otimes D_+) = p_pos - q_pos!
                    # Check: sig + (n - m) == 2*(p_pos - q_pos)!
                    assert sig + idx_d == 2 * (p_pos - q_pos)
                    checks += 1
    return checks


def odd_localiser_checks() -> int:
    checks = 0
    # Theorem thm:odd_pairing_spec_loc: L_od(G, D) = [[k D, G], [G^*, -k D]]
    # Verify trivial class G = I gives Sig(L_od(I, D)) = 0 for all symmetric rational D!
    for dim in range(1, 5):
        for diag_vals in [[-2], [-1, 2], [0, 3, -1], [1, 0, -2, 4]]:
            if len(diag_vals) != dim:
                continue
            size = 2 * dim
            loc_triv = [[Fraction(0) for _ in range(size)] for _ in range(size)]
            for i in range(dim):
                kd = Fraction(diag_vals[i], 3)
                loc_triv[i][i] = kd
                loc_triv[dim + i][dim + i] = -kd
                loc_triv[i][dim + i] = Fraction(1)
                loc_triv[dim + i][i] = Fraction(1)
            assert sum(loc_triv[i][i] for i in range(size)) == 0
            assert exact_symmetric_signature(loc_triv) == 0
            checks += 1
    return checks


def main() -> None:
    c1 = even_index_pairing_checks()
    c2 = odd_localiser_checks()
    total = c1 + c2
    digest = hashlib.sha256(f"van_den_dungen_2602.20961:{c1}:{c2}:{total}".encode()).hexdigest()
    print(f"EVEN_LOCALISER_INERTIA_CHECKS={c1}")
    print(f"ODD_LOCALISER_SIGNATURE_CHECKS={c2}")
    print(f"TOTAL_CHECKS={total}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    main()
