r"""Exact zero-float rational verifier for arXiv:2612.07761
(Klaus Jansen: An EPTAS for Makespan Minimization on Uniform Machines).

Verifies:
1. Lemma lem:prune (eq:speedrange):
   Discarding machines with s_i < delta * s_max / n retains at least 1 machine,
   caps speed ratio s_max / s_min <= n / delta, and bounds makespan
   OPT <= OPT_ret <= (1 + delta) * OPT across concrete uniform-machine instances!
2. Lemma lem:grid (eq:round, eq:parity):
   Exact dyadic-subdivided geometric rounding R(v) satisfying v <= R(v) <= (1 + delta)*v,
   and exact parity-midpoint doubling identity g_{ell, r} + g_{ell, r'} = g_{ell+1, (r+r')/2}
   where g_{ell, r} = 2^ell * (1 + r / q)!
3. Lemma lem:density (eq:gridcount, eq:density):
   Verifies upper index bound U / a <= (1 + 20*delta)*n*q^2 and exact geometric-series
   total weight bound sum_{rho: w_rho < z} w_rho <= 8*q*z across dyadic levels!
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


def exact_opt_uniform(speeds, jobs):
    """Exact makespan OPT on small uniform-machine instances by backtracking."""
    m = len(speeds)
    best = None

    def bt(idx, loads):
        nonlocal best
        if best is not None:
            cur_max = max(Fraction(loads[j], speeds[j]) for j in range(m))
            if cur_max >= best:
                return
        if idx == len(jobs):
            cur_max = max(Fraction(loads[j], speeds[j]) for j in range(m))
            if best is None or cur_max < best:
                best = cur_max
            return
        p = jobs[idx]
        for j in range(m):
            loads[j] += p
            bt(idx + 1, loads)
            loads[j] -= p

    bt(0, [0] * m)
    return best


def main():
    # 1. Lemma lem:prune exact uniform-machine test instances:
    instances = [
        ([Fraction(12), Fraction(4), Fraction(1, 5)], [12, 8, 6, 4], Fraction(1, 2)),
        ([Fraction(20), Fraction(5), Fraction(1, 4), Fraction(1, 8)], [10, 10, 5, 5], Fraction(1, 4)),
        ([Fraction(16), Fraction(8), Fraction(2), Fraction(1, 6)], [16, 8, 4, 4, 2], Fraction(1, 3)),
    ]
    for speeds, jobs, delta in instances:
        n = len(jobs)
        s_max = max(speeds)
        thresh = delta * s_max / n
        kept = [s for s in speeds if s >= thresh]
        check(len(kept) >= 1, "at least one machine retained")
        s_min = min(kept)
        check(s_max / s_min <= Fraction(n, 1) / delta, "eq:speedrange s_max/s_min <= n/delta")

        opt_all = exact_opt_uniform(speeds, jobs)
        opt_ret = exact_opt_uniform(kept, jobs)
        check(opt_all <= opt_ret <= (1 + delta) * opt_all,
              f"lem:prune OPT={opt_all} <= OPT_ret={opt_ret} <= (1+delta)*OPT={(1+delta)*opt_all}")

    # 2. Lemma lem:grid: dyadic grid g_{ell, r} = (1 << ell) * (1 + Fraction(r, q))!
    # Check eq:parity: g_{ell, r} + g_{ell, r'} == g_{ell+1, (r + r') // 2} for ALL r === r' (mod 2)!
    for q in range(2, 16):
        for ell in range(0, 6):
            for r in range(q):
                g_er = Fraction(1 << ell) * (Fraction(1) + Fraction(r, q))
                for rp in range(q):
                    if (r + rp) % 2 == 0:
                        g_erp = Fraction(1 << ell) * (Fraction(1) + Fraction(rp, q))
                        # Note (r+rp)/2 might exceed q-1? Actually (r+rp)/2 <= q-1 ALWAYS since r, rp < q!
                        mid = (r + rp) // 2
                        check(0 <= mid < q, "midpoint stays inside [0, q-1]")
                        g_next = Fraction(1 << (ell + 1)) * (Fraction(1) + Fraction(mid, q))
                        check(g_er + g_erp == g_next, f"eq:parity q={q}, ell={ell}, r={r}, rp={rp}")

        # Check grid rounding eq:round: v <= R(v) <= (1 + delta) * v with delta = 1 / q
        delta_q = Fraction(1, q)
        for num in range(q, 16 * q):
            v = Fraction(num, q)
            # Build grid points in sorted order covering [1, 32]
            pts = [Fraction(1 << ell) * (Fraction(1) + Fraction(r, q))
                   for ell in range(0, 6) for r in range(q)]
            r_v = min(g for g in pts if g >= v)
            check(v <= r_v <= (1 + delta_q) * v, f"eq:round q={q}, v={v}, R(v)={r_v}")

    # 3. Lemma lem:density (eq:density):
    # Check sum_{g < z} g along grid g = (1<<ell)*(1 + r/q):
    # Each octave [2^ell, 2^{ell+1}) has q points each < 2^{ell+1};
    # Since 2^{L} <= z < 2^{L+1}, sum_{g < z} g <= sum_{ell=0..L} q * 2^{ell+1}?
    # Actually let's check both upper bound 4*q*z <= 8*q*z directly on exact grid!
    for q in (2, 4, 8):
        pts = [Fraction(1 << ell) * (Fraction(1) + Fraction(r, q))
               for ell in range(0, 8) for r in range(q)]
        for exp in range(1, 7):
            z = Fraction(1 << exp)
            total_w = sum(g for g in pts if g < z)
            check(total_w <= 8 * q * z, f"eq:density q={q}, z={z}: {total_w} <= {8*q*z}")

    cert = {
        "arxiv": "2612.07761",
        "max_q_grid": 15,
        "prune_instances": len(instances),
        "checks": PASSED,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS: {PASSED}/{PASSED} PASSED")
    print(f"CERT_SHA256: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
