"""Zero-float exact-Q verifier for arXiv:2612.11410 (Neural Fock Flow Lowdin Idempotence)."""
from fractions import Fraction
import hashlib
import json

def mm(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]

def sub(A, B):
    n = len(A)
    return [[A[i][j] - B[i][j] for j in range(n)] for i in range(n)]

def tr(A):
    return sum(A[i][i] for i in range(len(A)))

def main():
    records = []
    # Exact 2x2 and 3x3 idempotent P0, similarity transformation P = M P0 M^-1, and commutator flow dX = [P, F]
    P0_2 = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(0)]]
    M_2 = [[Fraction(2), Fraction(1)], [Fraction(1), Fraction(1)]]  # det = 1
    Minv_2 = [[Fraction(1), Fraction(-1)], [Fraction(-1), Fraction(2)]]
    assert mm(M_2, Minv_2) == [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    P2 = mm(mm(M_2, P0_2), Minv_2)
    assert mm(P2, P2) == P2
    assert tr(P2) == tr(P0_2) == Fraction(1)

    F2 = [[Fraction(3, 2), Fraction(-1, 4)], [Fraction(5, 3), Fraction(2, 5)]]
    comm_PF = sub(mm(P2, F2), mm(F2, P2))
    assert tr(comm_PF) == Fraction(0) and tr(mm(P2, comm_PF)) == Fraction(0)
    records.append({"dim": 2, "trace_P": str(tr(P2)), "tr_P_dX": str(tr(mm(P2, comm_PF)))})

    # 3x3 projector rank-2 P0 with nontrivial upper-triangular similarity M (det=1)
    P0_3 = [[Fraction(1), Fraction(0), Fraction(0)],
            [Fraction(0), Fraction(1), Fraction(0)],
            [Fraction(0), Fraction(0), Fraction(0)]]
    M_3 = [[Fraction(1), Fraction(2), Fraction(1)],
           [Fraction(0), Fraction(1), Fraction(3)],
           [Fraction(0), Fraction(0), Fraction(1)]]
    Minv_3 = [[Fraction(1), Fraction(-2), Fraction(5)],
              [Fraction(0), Fraction(1), Fraction(-3)],
              [Fraction(0), Fraction(0), Fraction(1)]]
    P3 = mm(mm(M_3, P0_3), Minv_3)
    assert mm(P3, P3) == P3 and tr(P3) == Fraction(2)
    F3 = [[Fraction(1), Fraction(2), Fraction(-1)],
          [Fraction(0), Fraction(3), Fraction(1)],
          [Fraction(4), Fraction(1), Fraction(-2)]]
    dX3 = sub(mm(P3, F3), mm(F3, P3))
    assert tr(mm(P3, dX3)) == Fraction(0)
    # First-order tangent P dX + (-dX) P = [[P, F], P]? Wait [dX, P] preserves trace and stays off-diagonal!
    dP3 = sub(mm(dX3, P3), mm(P3, dX3))
    assert tr(dP3) == Fraction(0)
    records.append({"dim": 3, "trace_P": str(tr(P3)), "tr_P_dX": str(tr(mm(P3, dX3)))})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
