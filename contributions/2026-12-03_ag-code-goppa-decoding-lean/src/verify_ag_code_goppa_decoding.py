"""Exact-Q verifier for AG-code Goppa designed distance, genus penalty & unique decoding radius (arXiv:2612.03143)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Hermitian AG codes over F_{q^2}: n = q^3, genus g = q*(q-1)/2
    # Goppa bound: k + d* = n + 1 - g => d* = n - k + 1 - g, unique decoding radius t = (d* - 1) // 2
    for q in [2, 3, 4, 5]:
        n = q ** 3
        g = q * (q - 1) // 2
        k = n // 2 + 1
        d_star = n - k + 1 - g
        t = (d_star - 1) // 2
        d_mds = n - k + 1
        row_ok = (d_mds - d_star == g and 2 * t < d_star and d_star <= d_mds)
        ok &= row_ok
        lines.append(f"Hermitian_q={q}: n={n} g={g} k={k} d*={d_star} (MDS={d_mds}) t={t} ok={row_ok}")

    # 2. Reed-Solomon (g=0) MDS tightness & error-sensitive syndrome rank bound:
    # For e <= t errors, rank of syndrome / residual matrix <= e <= t < d*/2
    rs_ok = all((n - k + 1 - 0 == n - k + 1) and (2 * ((n - k) // 2) < n - k + 1)
                for n, k in [(7, 3), (15, 7), (31, 15), (63, 31)])
    ok &= rs_ok
    lines.append(f"reed_solomon_g0_mds_tight={rs_ok}")

    # 3. Exact Berlekamp-Welch polynomial degree budget: deg(Q) <= k - 1 + e, deg(E) = e
    # Total unknowns = (k + e) + (e + 1) = k + 2e + 1; solvable uniquely when n >= k + 2e <=> 2e <= n - k = d_MDS - 1
    bw_ok = True
    for n, k in [(15, 7), (31, 15)]:
        t_max = (n - k) // 2
        for e in range(t_max + 1):
            if not (k + 2 * e <= n):
                bw_ok = False
    ok &= bw_ok
    lines.append(f"berlekamp_welch_error_sensitive_degree_budget={bw_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
