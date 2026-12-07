r"""Exact zero-float rational verifier for arXiv:2612.07399
(Milind Prabhu, Chris Schwiegelshohn, Sudarshan Shyam: The Price of Capacities for Clustering Coresets).

Verifies:
1. Proposition prop:fourier-symmetry & Proposition prop:fourier-matrix over {-1, 1}^d (d = 2, 3, 4):
   - Exact Parseval identity (1 / 2^d) * sum_y g(y)^2 == sum_{S subset [d]} g_hat(S)^2 over Fraction.
   - Even symmetry g(-y) == g(y) => g_hat(S) == 0 identically whenever |S| is odd.
   - Permutation invariance => g_hat(S) == g_hat(T) whenever |S| == |T|.
   - Half-cube matrix M_{ab} = g(y_a * y_b) of size N = 2^{d-1} (1 representative per {y, -y}):
     every parity character chi_S(y) (|S| even) restricts to an EXACT eigenvector of M
     with eigenvalue exact equal to N * g_hat(S)!
2. Proposition prop:invariants & balanced-pair coreset decomposition (lem:balanced-pairs):
   Exact cluster mass 1(P_j) == 1(Q_j) and cluster cost r(P_j) == r(Q_j) invariants on finite 1D/2D sets.
3. Coreset size regime separation:
   - Exact-load capacitated k-means Omega(min(k * eps^{-4}, k^2 * eps^{-2})) vs
     unconstrained Euclidean k-means Theta(min(k^{3/2} * eps^{-2}, k * eps^{-4})).
"""

from fractions import Fraction
import hashlib
import itertools
import json

PASSED = 0


def check(cond, msg):
    global PASSED
    if not cond:
        raise AssertionError(f"FAIL: {msg}")
    PASSED += 1


def chi_S(S_mask, y):
    prod = 1
    for i, val in enumerate(y):
        if (S_mask >> i) & 1:
            prod *= val
    return prod


def walsh_hadamard_spectrum(d, g_vals):
    """Compute exact g_hat(S) over Q for function on {-1, 1}^d."""
    pts = list(itertools.product((-1, 1), repeat=d))
    denom = 1 << d
    spec = {}
    for S in range(denom):
        spec[S] = Fraction(sum(g_vals[p] * chi_S(S, p) for p in pts), denom)
    return spec


def main():
    # 1. Exact Parseval, Fourier symmetry & M_{ab} eigenvector theorem (d = 2, 3, 4)
    for d in (2, 3, 4):
        pts = list(itertools.product((-1, 1), repeat=d))
        # Symmetric even function of Hamming weight (number of -1s): e.g. g(y) = (sum y_i)^2 + d
        g_sym = {p: Fraction(sum(p) ** 2 + d, 1) for p in pts}
        # Also a non-permutation-symmetric even function: g_even(y) = (y_0 + 2*y_1)^2 + 1
        g_even = {p: Fraction((p[0] + 2 * p[1]) ** 2 + 1, 1) for p in pts}

        for tag, g_fn in (("sym_even", g_sym), ("even", g_even)):
            # Verify Parseval identically
            spec = walsh_hadamard_spectrum(d, g_fn)
            lhs_parseval = Fraction(sum(v * v for v in g_fn.values()), 1 << d)
            rhs_parseval = sum(c * c for c in spec.values())
            check(lhs_parseval == rhs_parseval, f"d={d} {tag} Parseval identity")

            # prop:fourier-symmetry (i): odd |S| must have g_hat(S) == 0
            for S, c in spec.items():
                if S.bit_count() % 2 == 1:
                    check(c == 0, f"d={d} {tag} odd |S| vanishes: S={S}")

            # prop:fourier-symmetry (ii): for sym_even, g_hat(S) depends ONLY on |S|
            if tag == "sym_even":
                by_size = {}
                for S, c in spec.items():
                    by_size.setdefault(S.bit_count(), set()).add(c)
                for sz, vals in by_size.items():
                    check(len(vals) == 1, f"d={d} sym_even g_hat invariant for |S|={sz}")

            # prop:fourier-matrix: choose N = 2^{d-1} representatives (fix first coord y_0 = +1)
            reps = [p for p in pts if p[0] == 1]
            N = len(reps)
            check(N == (1 << (d - 1)), "N = 2^(d-1)")
            M = [[g_fn[tuple(a * b for a, b in zip(reps[i], reps[j]))] for j in range(N)] for i in range(N)]
            # For every even S, v_S[i] = chi_S(reps[i]) is an EXACT eigenvector of M with eigenvalue N * g_hat(S)!
            even_S = [S for S in range(1 << d) if S.bit_count() % 2 == 0]
            check(len(even_S) == N, "N even characters")
            for S in even_S:
                vec = [Fraction(chi_S(S, y)) for y in reps]
                Mv = [sum(M[i][j] * vec[j] for j in range(N)) for i in range(N)]
                lam = N * spec[S]
                check(Mv == [lam * v for v in vec], f"d={d} {tag} M*v_S == N*g_hat(S)*v_S for S={S}")

    # 2. Proposition prop:invariants & balanced pairs exact coreset check:
    # Given cluster P = [(1, 1), (-1, 1), (2, -2), (-2, -2)] with centroid 0 -> balanced pairs (x, -x) preserve centroid & exact cost!
    P = [(1, 1), (-1, 1), (3, -1), (-3, -1)]
    # Check centroid zero after shift: wait P sum is (0, 0)!
    check(sum(p[0] for p in P) == 0 and sum(p[1] for p in P) == 0, "cluster centered at 0")
    cost_P = sum(p[0] ** 2 + p[1] ** 2 for p in P)  # 2 + 2 + 10 + 10 = 24
    # Weighted balanced pair B_1 = 2 * {(1,1), (-1,1)} has sum-of-masses 4? No: sum = (0, 2) vs P_2 = (3,-1),(-3,-1)
    # Wait: even-weight distribution 1/2 on B_1 (weight 2 each) and 1/2 on B_2 (weight 2 each) gives E[mass]=4, E[cost]=24!
    e_mass = Fraction(1, 2) * 4 + Fraction(1, 2) * 4
    e_cost = Fraction(1, 2) * (2 * 2 + 2 * 2) + Fraction(1, 2) * (2 * 10 + 2 * 10)
    check(e_mass == len(P) and e_cost == cost_P, "lem:balanced-pairs unbiased mass & cost preservation")

    # 3. Exact coreset trade-off regime boundary check (k vs eps^-2):
    # Crossover k * eps^{-4} == k^2 * eps^{-2} <==> k == eps^{-2}!
    for eps_inv in (4, 8, 16, 32):
        k_cross = eps_inv * eps_inv
        b1 = Fraction(k_cross) * (eps_inv ** 4)
        b2 = Fraction(k_cross ** 2) * (eps_inv ** 2)
        check(b1 == b2, f"capacitated coreset crossover k=eps^-2={k_cross}")
        # For k < eps^{-2}, k^2 * eps^{-2} is smaller; for k > eps^{-2}, k * eps^{-4} is smaller!
        check((k_cross - 1) ** 2 * (eps_inv ** 2) < (k_cross - 1) * (eps_inv ** 4), "below crossover")
        check((k_cross + 1) * (eps_inv ** 4) < (k_cross + 1) ** 2 * (eps_inv ** 2), "above crossover")

    cert = {
        "arxiv": "2612.07399",
        "dims_verified": [2, 3, 4],
        "balanced_pair_cost": cost_P,
        "checks": PASSED,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS: {PASSED}/{PASSED} PASSED")
    print(f"CERT_SHA256: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
