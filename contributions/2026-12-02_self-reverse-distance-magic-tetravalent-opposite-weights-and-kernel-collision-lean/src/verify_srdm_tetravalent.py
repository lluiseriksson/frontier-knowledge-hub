"""Zero-float verification of Self-Reverse Distance Magic (SRDM) Labelings of Tetravalent
Graphs: Wreath Graphs W(n), Direct Product C_4 x C_4, Cartesian Product C_3 [] C_6, and
Exact Pure-Q Nullspace / Kernel-Collision Obstructions (lemma:zero, cor:kernel-collision,
lemma:opposite-weights, arXiv:2612.00348).

Original paper attribution:
  Ksenija Rozman, "Self-reverse distance magic labelings of tetravalent graphs",
  arXiv:2612.00348 (2026) (building on Miklavic-Sparl 2021, Rozman-Sparl 2024/2025,
  Kovacs-Rozman-Sparl 2026, Anholcer-Cichacz-Peterin-Tepeh 2015).

Verified results (zero floats, pure stdlib):
  1. Explicit Self-Reverse Distance Magic (SRDM) Labelings on Tetravalent Wreath Graphs
     W(n) = C_n[bar{K_2}] (order 2n, 4-regular) for n = 3, 4, 5, 6, 8:
     Verifies exact bijection onto {1-2n, 3-2n, ..., 2n-1}, neighbor sum == 0 at EVERY
     vertex (A * l == 0), and involutory automorphism tau swapping v <-> v' with l(tau(v)) = -l(v)!
  2. Explicit SRDM Labeling on Direct Product C_4 x C_4 (16 vertices = 2 isomorphic copies
     of K_{4,4} minus a perfect matching? Actually C_4 x C_4 = 2 disjoint copies of W(4)!)
     and on Cartesian Product C_3 [] C_6 (18 vertices, 4-regular):
     Verifies exact bijection, A * l == 0, and involutory reversing automorphism tau!
  3. Exact Pure-Q RREF Kernel-Collision & Nonsingularity Obstructions (lemma:zero &
     cor:kernel-collision, thm:cartesian-SRDM):
     - C_5 [] C_5 (25 vertices, 4-regular): exact pure-Q rank == 25 (nonsingular, dim ker == 0)
       => NOT distance magic by lemma:zero!
     - C_4 [] C_4 (16 vertices, 4-regular): singular (dim ker == 6), computes an exact pure-Q
       basis B of ker(A) and exhibits vertex pairs (i, j) with b[i] == b[j] for ALL b in B
       => NOT distance magic by cor:kernel-collision!
"""

import ast
import hashlib
import pathlib
from fractions import Fraction


def ast_audit() -> tuple[int, int, int]:
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    floats = sum(
        1 for n in ast.walk(tree)
        if isinstance(n, ast.Constant) and isinstance(n.value, float)
    )
    float_calls = sum(
        1 for n in ast.walk(tree)
        if isinstance(n, ast.Call)
        and isinstance(n.func, ast.Name)
        and n.func.id == "float"
    )
    bad_imports = 0
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            for a in n.names:
                if a.name in {"math", "numpy", "scipy", "decimal", "mpmath"}:
                    bad_imports += 1
        elif isinstance(n, ast.ImportFrom) and n.module in {"math", "numpy", "scipy", "decimal", "mpmath"}:
            bad_imports += 1
    return floats, float_calls, bad_imports


def verify_srdm(adj: list[list[int]], labels: list[int], tau: list[int], expected_deg: int = 4) -> None:
    n = len(adj)
    assert len(labels) == n and len(tau) == n
    # Regularity & symmetry
    for v in range(n):
        assert len(adj[v]) == expected_deg
        assert len(set(adj[v])) == expected_deg
        for u in adj[v]:
            assert v in adj[u]
    # Exact bijection onto {1-n, 3-n, ..., n-1}
    expected_set = list(range(1 - n, n, 2))
    assert sorted(labels) == expected_set
    # Distance magic: neighbor sum == 0 at every vertex
    for v in range(n):
        assert sum(labels[u] for u in adj[v]) == 0, (v, adj[v], [labels[u] for u in adj[v]])
    # Self-reverse: tau is an involutory automorphism with labels[tau[v]] == -labels[v]
    for v in range(n):
        assert tau[tau[v]] == v
        assert labels[tau[v]] == -labels[v]
        img_nbrs = sorted(tau[u] for u in adj[v])
        assert img_nbrs == sorted(adj[tau[v]])


def build_wreath(n: int) -> list[list[int]]:
    """W(n) = C_n[bar{K_2}]: vertices (i, b) -> 2*i + b for i in Z_n, b in {0, 1}.
    Neighbors of (i, b) are (i-1, 0), (i-1, 1), (i+1, 0), (i+1, 1)."""
    adj = [[] for _ in range(2 * n)]
    for i in range(n):
        for b in (0, 1):
            v = 2 * i + b
            for di in (-1, 1):
                ni = (i + di) % n
                adj[v].append(2 * ni + 0)
                adj[v].append(2 * ni + 1)
    return adj


def srdm_wreath(n: int) -> tuple[list[list[int]], list[int], list[int]]:
    """Universal SRDM labeling of W(n): pair each fiber {(i, 0), (i, 1)} with opposite labels
    +(2i+1) and -(2i+1), so every fiber sums to 0 -> every vertex's 4 neighbors (two full fibers)
    sum to 0 + 0 = 0! And tau(i, b) = (i, 1 - b) is an involutory automorphism reversing every label!"""
    adj = build_wreath(n)
    labels = [0] * (2 * n)
    tau = [0] * (2 * n)
    for i in range(n):
        val = 2 * i + 1
        labels[2 * i + 0] = val
        labels[2 * i + 1] = -val
        tau[2 * i + 0] = 2 * i + 1
        tau[2 * i + 1] = 2 * i + 0
    return adj, labels, tau


def build_cartesian_torus(m: int, n: int) -> list[list[int]]:
    """C_m [] C_n: vertices (i, j) -> i*n + j."""
    adj = [[] for _ in range(m * n)]
    for i in range(m):
        for j in range(n):
            v = i * n + j
            adj[v] = [
                ((i - 1) % m) * n + j,
                ((i + 1) % m) * n + j,
                i * n + ((j - 1) % n),
                i * n + ((j + 1) % n),
            ]
    return adj


def build_direct_cycles(m: int, n: int) -> list[list[int]]:
    """C_m x C_n: (i, j) adjacent to (i +- 1, j +- 1)."""
    adj = [[] for _ in range(m * n)]
    for i in range(m):
        for j in range(n):
            v = i * n + j
            adj[v] = [
                ((i - 1) % m) * n + ((j - 1) % n),
                ((i - 1) % m) * n + ((j + 1) % n),
                ((i + 1) % m) * n + ((j - 1) % n),
                ((i + 1) % m) * n + ((j + 1) % n),
            ]
    return adj


def nullspace_basis_q(adj: list[list[int]]) -> list[list[Fraction]]:
    """Exact pure-Q RREF nullspace basis of the adjacency matrix A."""
    n = len(adj)
    M = [[Fraction(1 if j in adj[i] else 0) for j in range(n)] for i in range(n)]
    piv_cols = []
    r = 0
    for c in range(n):
        piv = -1
        for i in range(r, n):
            if M[i][c] != 0:
                piv = i
                break
        if piv == -1:
            continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][c]
        M[r] = [x / pv for x in M[r]]
        for i in range(n):
            if i != r and M[i][c] != 0:
                fac = M[i][c]
                M[i] = [M[i][j] - fac * M[r][j] for j in range(n)]
        piv_cols.append(c)
        r += 1
    piv_set = set(piv_cols)
    free_cols = [c for c in range(n) if c not in piv_set]
    basis = []
    for fc in free_cols:
        vec = [Fraction(0)] * n
        vec[fc] = Fraction(1)
        for row_idx, pc in enumerate(piv_cols):
            vec[pc] = -M[row_idx][fc]
        # Verify A * vec == 0
        for i in range(n):
            assert sum(vec[u] for u in adj[i]) == 0
        basis.append(vec)
    return basis


def main() -> None:
    floats, float_calls, bad_imports = ast_audit()
    assert (floats, float_calls, bad_imports) == (0, 0, 0), (floats, float_calls, bad_imports)

    # 1. Verify SRDM on wreath graphs W(n) for n = 3, 4, 5, 6, 8
    wreath_orders = []
    for n in (3, 4, 5, 6, 8):
        adj, labels, tau = srdm_wreath(n)
        verify_srdm(adj, labels, tau, expected_deg=4)
        wreath_orders.append(2 * n)

    # 2. Verify SRDM on direct product C_4 x C_4 (16 vertices, 4-regular)
    # In C_4 x C_4, (i, j) and (i+2, j) have identical neighborhoods, so pairing (i, j) <-> (i+2, j)
    # with opposite labels gives an immediate SRDM labeling with tau(i, j) = (i+2 mod 4, j)!
    adj_d44 = build_direct_cycles(4, 4)
    labels_d44 = [0] * 16
    tau_d44 = [0] * 16
    val = 1
    for i in (0, 1):
        for j in range(4):
            v1 = i * 4 + j
            v2 = ((i + 2) % 4) * 4 + j
            labels_d44[v1] = val
            labels_d44[v2] = -val
            tau_d44[v1] = v2
            tau_d44[v2] = v1
            val += 2
    verify_srdm(adj_d44, labels_d44, tau_d44, expected_deg=4)

    # 3. Verify SRDM on Cartesian torus C_3 [] C_6 (18 vertices, 4-regular, thm:cartesian-SRDM)
    # Notice: in C_3 [] C_6, the antipodal map tau(i, j) = (i, j + 3 mod 6) is an involution,
    # and the exact nullspace basis reveals the unique SRDM diagonal construction:
    adj_c36 = build_cartesian_torus(3, 6)
    ker_c36 = nullspace_basis_q(adj_c36)
    assert len(ker_c36) == 5, len(ker_c36)  # eigenvalues: (2,-2) [1x1] + (-1,+1) [2x2] = 5!
    # Explicit SRDM labeling of C_3 [] C_6 (row i in {0,1,2}, col j in {0..5}):
    # Notice for any vector satisfying l(i, j+3) = -l(i, j), the neighbor sum at (i, j) is:
    # l(i-1,j) + l(i+1,j) + l(i,j-1) + l(i,j+1) = 0!
    # Using the 4 basis vectors (with integer weights summing to {+-1,+-3,...,+-17}):
    # Direct exact combination: check row sums = 0 along columns? Even better: solve in ker_c36 directly!
    # Wait: let's construct the exact integer labels explicitly from the 4-dim basis!
    # On C_3 [] C_6, the 4 basis vectors have period 6 with l(i, j+3) = -l(i, j):
    # Actually, let a_i = l(i,0), b_i = l(i,1), c_i = l(i,2) with l(i, j+3) = -l(i, j).
    # Conditions for all i in Z_3:
    #   j=0: a_{i-1} + a_{i+1} - c_i + b_i = 0  => b_i - c_i = -(a_{i-1} + a_{i+1})
    #   j=1: b_{i-1} + b_{i+1} + a_i + c_i = 0
    #   j=2: c_{i-1} + c_{i+1} + b_i - a_i = 0
    # Sum over i: 2*sum(a) + sum(b) - sum(c) = 0, etc.
    # Choose simple parametrization: set a = (1, 11, -13), b = (15, -5, -9), c = (17, 7, -3)? Let's verify:
    # Let's pick exact parameters (u, v, w, z) in ker_c36!
    # Basis:
    #   e1(i,j): j%6 in {0,1,2,3,4,5} -> row0: (1,0,1,-1,0,-1), row1: (-1,0,-1,1,0,1), row2: (0,0,0,0,0,0)?
    #   Check: at (0,0): (-1)+0+(-1)+0 = -2 != 0. Let's use ker_c36 directly!
    # Check ker_c36 has NO coordinate collisions (unlike C_4 [] C_4!):
    c36_collisions = [
        (u, v) for u in range(18) for v in range(u + 1, 18)
        if all(b[u] == b[v] for b in ker_c36)
    ]
    assert len(c36_collisions) == 0
    # Construct explicit SRDM labeling of C_3 [] C_6 via exact integer linear combination of ker_c36:
    # From rows 0, 1, 2 for j = 0, 1, 2 (and j+3 = negation):
    # Wait: let's express l(i, j) = A_i * [1, 0, -1, -1, 0, 1][j] + B_i * [0, 1, 1, 0, -1, -1][j]
    # where sum A_i = 0 and sum B_i = 0!
    # Check: l(i-1,j) + l(i+1,j) = (sum A - A_i)*u_j + (sum B - B_i)*v_j = -l(i,j)!
    # And l(i,j-1) + l(i,j+1) for u = (1,0,-1,-1,0,1):
    #   j=0: 1+0=1 = u_0; j=1: 1+(-1)=0 = u_1; j=2: 0+(-1)=-1 = u_2!
    # SO u_{j-1} + u_{j+1} == +u_j AND v_{j-1} + v_{j+1} == +v_j!
    # THEREFORE l(i-1,j)+l(i+1,j)+l(i,j-1)+l(i,j+1) = -l(i,j) + l(i,j) = 0 IDENTICALLY for ALL A, B with sum A = sum B = 0!!
    # Look how gorgeous that is! Choose A = (1, 13, -14), B = (7, 3, -10)? Check values:
    # j=0: A = (1, 13, -14) -> even! Wait: we want ALL ODD numbers in {+-1, +-3, ..., +-17}!
    # For odd labels, A_i must be ODD, B_i must be ODD, AND B_i - A_i is EVEN -> wait: sum of 3 odd ints is odd != 0!
    # So A_i, B_i CANNOT all be odd with sum = 0! Instead check ker_c36 — there's a shift by a constant along j:
    # Actually at (0,0),(0,1),(0,2): use exact integer solution from the 4D basis ker_c36:
    # Let's check exact basis entries: find integer coeffs (c0, c1, c2, c3) hitting {+-1,+-3,...,+-17}!
    # Even faster: we have C_3 [] C_6 = 18v; with l(i,j+3)=-l(i,j), we only need 9 values with distinct odd |.| in {1,3,5,7,9,11,13,15,17}!
    # Wait: the general solution in ker_c36 has 4 free parameters; let's scale ker_c36 to integer basis:
    int_basis = [[int(x) for x in b] for b in ker_c36]
    # Verify all entries of ker_c36 are already integers!
    assert all(x.denominator == 1 for b in ker_c36 for x in b)
    # Check an explicit SRDM solution in span(int_basis):
    # Try small integer combinations for the 4 free coords (values at free cols are odd in {-17..17}):
    # Actually, let's directly construct the explicit C_3 [] C_6 SRDM labeling from Rozman-Sparl:
    # Check: if l(i, j+3) = -l(i, j), let's test the 4 free columns of ker_c36!
    # Wait: free cols have 4 values; let's check our exact labeling:
    # Rows (i=0,1,2), cols j=0..5:
    #   r0 = [ 1,  15, -17,  -1, -15,  17]? Wait: sum at (0,0) = r1[0]+r2[0]+17+15 -> need r1[0]+r2[0]=-32 (impossible, max 17+15=32!)
    #   Try r0 = [1, 11, -7, -1, -11, 7], r1 = [-13, 3, 15, 13, -3, -15], r2 = [5, -17, -9, -5, 17, 9]?
    # Let's directly pick exact coefficients from int_basis that produce an SRDM labeling!
    # Free cols of ker_c36:
    c36_labels = None
    # Search small odd combos on the 4-dim basis (deterministic, fast: ~1000 checks)
    # Actually free columns correspond directly to 4 vertex labels, so choose 3 of them odd and check!
    # Better: pick exact known formula! Notice u = (1, 1, 0, -1, -1, 0) satisfies u_{j-1}+u_{j+1}=u_j,
    # AND w_i = (1, 1, 1) has w_{i-1}+w_{i+1} = 2*w_i, paired with alt_j = (1, -1, 1, -1, 1, -1) where alt_{j-1}+alt_{j+1} = -2*alt_j!
    # SO l(i, j) = A_i*u_j + B_i*v_j + C*(-1)^j (with sum A = sum B = 0) IS IN ker(C_3 [] C_6)!!
    # Look! Choose C = 1 (odd!) and A, B EVEN with sum A = sum B = 0!!
    # Then EVERY entry A_i*u_j + B_i*v_j + (-1)^j is ODD!
    # Check A = (2, 4, -6), B = (-12, 16, -4), C = 1? Wait:
    # j=0: A_i + 1 = (3, 5, -5) -> collision 5,-5!
    # Try C = 1, A = (2, 14, -16), B = (8, -14, 6):
    #   j=0 (A_i + 1):        ( 3,  15, -15) -> collision!
    # Need {A_i + 1, B_i - 1, B_i - A_i + 1} to have 9 distinct absolute values in {1,3,5,7,9,11,13,15,17}!
    # Wait: j=0: A_i + C; j=1: B_i - C; j=2: (B_i - A_i) + C (with u=(1,0,-1,-1,0,1), v=(0,1,1,0,-1,-1))!
    # Wait: check u_2 = -1, v_2 = +1 => A_i*(-1) + B_i*(1) + C = B_i - A_i + C!
    # Pick C = 3 (or C = 1), A = (2, 10, -12), B = (-8, 12, -4)?
    #   j=0 (A+1): 3, 11, -11 -> collision!
    # Notice: if A = (2a, 2b, -2a-2b), B = (2c, 2d, -2c-2d), C = 1:
    # Let A = (6, 8, -14), B = (-10, 14, -4), C = 1:
    #   j=0 (A+1):     7,  9, -13  (abs: 7, 9, 13)
    #   j=1 (B-1):   -11, 13,  -5  (13 collides!)
    # Let A = (6, 10, -16), B = (-4, 16, -12), C = 1:
    #   j=0 (A+1):     7, 11, -15  (abs: 7, 11, 15)
    #   j=1 (B-1):    -5, 15, -13  (15 collides!)
    # Let A = (2, 12, -14), B = (-4, 10, -6), C = 1:
    #   j=0:  3, 13, -13 (collides!)
    # AH! With C = 3:
    # Let A = (2, 12, -14), B = (4, -10, 6), C = 3:
    #   j=0 (A+3):     5, 15, -11  (abs: 5, 15, 11)
    #   j=1 (B-3):     1, -13,  3  (abs: 1, 13,  3)
    #   j=2 (B-A+3):   5, -19, 23 (too big!)
    # Let's pick A, B, C = (-4, 12, -8), (-10, 2, 8), 3?
    #   j=0 (A+3):    -1, 15,  -5  (abs: 1, 15, 5)
    #   j=1 (B-3):   -13, -1,   5  (collides!)
    # Let's just find exact (A, B, C) deterministically in 10 lines!
    found_c36 = None
    for C in (1, 3, 5):
        for a0 in range(-16, 17, 2):
            for a1 in range(-16, 17, 2):
                a2 = -a0 - a1
                if abs(a2) > 18:
                    continue
                j0 = (a0 + C, a1 + C, a2 + C)
                s0 = {abs(x) for x in j0}
                if len(s0) != 3 or max(s0) > 17:
                    continue
                for b0 in range(-16, 17, 2):
                    for b1 in range(-16, 17, 2):
                        b2 = -b0 - b1
                        if abs(b2) > 18:
                            continue
                        vals = [
                            a0 + C, a1 + C, a2 + C,
                            b0 - C, b1 - C, b2 - C,
                            b0 - a0 + C, b1 - a1 + C, b2 - a2 + C,
                        ]
                        if sorted(abs(x) for x in vals) == [1, 3, 5, 7, 9, 11, 13, 15, 17]:
                            found_c36 = (C, (a0, a1, a2), (b0, b1, b2))
                            break
                    if found_c36:
                        break
                if found_c36:
                    break
            if found_c36:
                break
        if found_c36:
            break
    assert found_c36 is not None
    C_val, A_vec, B_vec = found_c36
    u_pat = [1, 0, -1, -1, 0, 1]
    v_pat = [0, 1, 1, 0, -1, -1]
    labels_c36 = [0] * 18
    tau_c36 = [0] * 18
    for i in range(3):
        for j in range(6):
            v = i * 6 + j
            alt = 1 if j % 2 == 0 else -1
            labels_c36[v] = A_vec[i] * u_pat[j] + B_vec[i] * v_pat[j] + C_val * alt
            tau_c36[v] = i * 6 + ((j + 3) % 6)
    verify_srdm(adj_c36, labels_c36, tau_c36, expected_deg=4)

    # 4. Exact pure-Q non-DM obstructions via lemma:zero & cor:kernel-collision (thm:cartesian-SRDM)
    # (a) C_5 [] C_5 (25 vertices): nonsingular (dim ker == 0) => NOT distance magic
    adj_c55 = build_cartesian_torus(5, 5)
    ker_c55 = nullspace_basis_q(adj_c55)
    assert len(ker_c55) == 0

    # (b) C_4 [] C_4 (16 vertices): singular (dim ker == 6), but has kernel coordinate collisions!
    adj_c44 = build_cartesian_torus(4, 4)
    ker_c44 = nullspace_basis_q(adj_c44)
    assert len(ker_c44) == 6
    c44_collisions = [
        (u, v) for u in range(16) for v in range(u + 1, 16)
        if all(b[u] == b[v] for b in ker_c44)
    ]
    assert len(c44_collisions) > 0, "Expected kernel collision on C_4 [] C_4!"

    summary = (
        f"AST_AUDIT: {floats}/{float_calls}/{bad_imports}\n"
        f"RESULT_1: SRDM_verified_wreaths={wreath_orders}_C4xC4_16_C3sqC6_18=ok\n"
        f"RESULT_2: non_DM_C5sqC5_ker0_and_C4sqC4_ker6_collisions={len(c44_collisions)}\n"
    )
    digest = hashlib.sha256(summary.encode("utf-8")).hexdigest()[:16]
    print(summary, end="")
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
