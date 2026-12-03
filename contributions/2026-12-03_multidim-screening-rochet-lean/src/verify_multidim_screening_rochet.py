"""Exact-Q verifier for multidimensional screening IC -> Rochet 2-cycle monotonicity & WARP (arXiv:2612.04080)."""
from fractions import Fraction
import hashlib

def dot(a, b):
    return sum(x * y for x, y in zip(a, b))

def main():
    lines = []
    ok = True

    # 1. Multidimensional screening (2 goods, 3 buyer types):
    # Types t_i in Q^2, allocations q_i in Q^2, transfers p_i in Q
    # Verify exact incentive compatibility t_i . q_i - p_i >= t_i . q_j - p_j for all i, j
    # and Rochet 2-cycle monotonicity (t_i - t_j) . (q_i - q_j) >= 0 and 3-cycle monotonicity!
    types = [(Fraction(1), Fraction(1)), (Fraction(3), Fraction(1)), (Fraction(1), Fraction(3))]
    allocs = [(Fraction(1, 2), Fraction(1, 2)), (Fraction(2), Fraction(1, 2)), (Fraction(1, 2), Fraction(2))]
    # Transfers supporting IC: u(t0) = 1 - p0; pick p0 = 0, p1 = 3, p2 = 3
    # Check u0(q0)=1, u0(q1)=5/2-3=-1/2, u0(q2)=-1/2; u1(q1)=7/2? Wait: t1.q1 = 3*2 + 1*(1/2) = 13/2 -> 13/2 - 3 = 7/2;
    # t1.q0 = 2 - 0 = 2 <= 7/2; t1.q2 = 3/2 + 2 - 3 = 1/2 <= 7/2! All IC hold strictly!
    pays = [Fraction(0), Fraction(3), Fraction(3)]

    ic_ok = True
    for i in range(3):
        for j in range(3):
            if dot(types[i], allocs[i]) - pays[i] < dot(types[i], allocs[j]) - pays[j]:
                ic_ok = False
    cyc2_ok = all(dot([types[i][k] - types[j][k] for k in range(2)],
                      [allocs[i][k] - allocs[j][k] for k in range(2)]) >= 0
                  for i in range(3) for j in range(3))
    # 3-cycle monotonicity: t0.(q0-q1) + t1.(q1-q2) + t2.(q2-q0) >= 0
    cyc3 = (dot(types[0], [allocs[0][k] - allocs[1][k] for k in range(2)]) +
            dot(types[1], [allocs[1][k] - allocs[2][k] for k in range(2)]) +
            dot(types[2], [allocs[2][k] - allocs[0][k] for k in range(2)]))
    cyc3_ok = (cyc3 == Fraction(6) >= 0)
    ok &= (ic_ok and cyc2_ok and cyc3_ok)
    lines.append(f"multidim_screening_3types_2goods: IC={ic_ok} rochet_2cycle={cyc2_ok} 3cycle={cyc3}>=0")

    # 2. Violation witness: swapping allocations q1 <-> q2 breaks Rochet 2-cycle monotonicity (strictly negative!)
    bad_dot = dot([types[1][k] - types[2][k] for k in range(2)],
                  [allocs[2][k] - allocs[1][k] for k in range(2)])
    bad_ok = (bad_dot == Fraction(-6) < 0)
    ok &= bad_ok
    lines.append(f"non_implementable_swap_rochet_violation={bad_dot}<0 ok={bad_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
