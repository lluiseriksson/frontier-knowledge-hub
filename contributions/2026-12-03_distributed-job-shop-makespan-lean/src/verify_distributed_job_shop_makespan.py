"""Exact-Q verifier for 2-machine Johnson flow/job-shop makespan & distributed multi-factory lower bounds (arXiv:2612.03178)."""
from fractions import Fraction
import hashlib

def cmax_2mach(jobs):
    # Exact 2-machine flow-shop makespan for ordered list of (p1, p2) pairs
    t1 = Fraction(0)
    t2 = Fraction(0)
    for p1, p2 in jobs:
        t1 += p1
        t2 = max(t1, t2) + p2
    return t2

def main():
    lines = []
    ok = True

    # 1. Exact 2-job 2-machine Johnson rule check: (2, 5) and (4, 1)
    # Order (1, 2): t1=2, t2=7; t1=6, t2=max(6,7)+1=8. Order (2, 1): t1=4, t2=5; t1=6, t2=max(6,5)+5=11!
    j1 = (Fraction(2), Fraction(5))
    j2 = (Fraction(4), Fraction(1))
    c12 = cmax_2mach([j1, j2])
    c21 = cmax_2mach([j2, j1])
    joh_ok = (c12 == Fraction(8) and c21 == Fraction(11) and c12 < c21)
    ok &= joh_ok
    lines.append(f"johnson_2job_2mach: C(1,2)={c12} < C(2,1)={c21} ok={joh_ok}")

    # 2. Exact 4-job 2-factory Distributed Job/Flow Shop Scheduling: exhaustive 2^4 = 16 factory assignments
    # Jobs (p1, p2): (2,5), (4,1), (3,4), (5,2) -> total M1=14, total M2=12 -> LB >= max(14/2, 12/2, max_job=7) = 7
    jobs4 = [(Fraction(2), Fraction(5)), (Fraction(4), Fraction(1)), (Fraction(3), Fraction(4)), (Fraction(5), Fraction(2))]
    # Order each factory optimally by Johnson rule (p1 < p2 first ascending p1, then p1 >= p2 descending p2)
    def johnson_order(js):
        left = sorted([j for j in js if j[0] < j[1]], key=lambda x: x[0])
        right = sorted([j for j in js if j[0] >= j[1]], key=lambda x: -x[1])
        return left + right

    best_cmax = Fraction(10 ** 6)
    for mask in range(16):
        f1 = [jobs4[i] for i in range(4) if (mask >> i) & 1 == 0]
        f2 = [jobs4[i] for i in range(4) if (mask >> i) & 1 == 1]
        c = max(cmax_2mach(johnson_order(f1)), cmax_2mach(johnson_order(f2)))
        if c < best_cmax:
            best_cmax = c
    lb = max(sum(j[0] for j in jobs4) / 2, sum(j[1] for j in jobs4) / 2, max(j[0] + j[1] for j in jobs4))
    djsp_ok = (lb == Fraction(7) and best_cmax == Fraction(9) and best_cmax >= lb)
    ok &= djsp_ok
    lines.append(f"djsp_4job_2factory: LB={lb} exact_OPT={best_cmax} OPT_ge_LB={djsp_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
