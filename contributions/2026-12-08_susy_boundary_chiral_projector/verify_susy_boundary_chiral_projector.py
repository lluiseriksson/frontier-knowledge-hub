"""Zero-float exact-Q verifier for arXiv:2612.11501 (N=2 SUSY Boundary Chiral Projectors)."""
from fractions import Fraction
import hashlib
import json

def mat_mul(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]

def mat_add(A, B, sA=Fraction(1), sB=Fraction(1)):
    n = len(A)
    return [[sA * A[i][j] + sB * B[i][j] for j in range(n)] for i in range(n)]

def main():
    records = []
    I2 = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    Z2 = [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]]
    for name, G in [
        ("sigma3", [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(-1)]]),
        ("sigma1", [[Fraction(0), Fraction(1)], [Fraction(1), Fraction(0)]]),
    ]:
        assert mat_mul(G, G) == I2
        Pp = mat_add(I2, G, Fraction(1, 2), Fraction(1, 2))
        Pm = mat_add(I2, G, Fraction(1, 2), Fraction(-1, 2))
        assert mat_add(Pp, Pm) == I2
        assert mat_mul(Pp, Pp) == Pp and mat_mul(Pm, Pm) == Pm
        assert mat_mul(Pp, Pm) == Z2 and mat_mul(Pm, Pp) == Z2
        records.append({"gamma": name, "dim": 2, "trace_Pp": str(Pp[0][0] + Pp[1][1])})

    I4 = [[Fraction(1 if i == j else 0) for j in range(4)] for i in range(4)]
    Z4 = [[Fraction(0) for _ in range(4)] for _ in range(4)]
    G4 = [[Fraction(0) for _ in range(4)] for _ in range(4)]
    G4[0][2] = G4[2][0] = Fraction(1)
    G4[1][3] = G4[3][1] = Fraction(-1)
    assert mat_mul(G4, G4) == I4
    Pp4 = mat_add(I4, G4, Fraction(1, 2), Fraction(1, 2))
    Pm4 = mat_add(I4, G4, Fraction(1, 2), Fraction(-1, 2))
    assert mat_add(Pp4, Pm4) == I4 and mat_mul(Pp4, Pp4) == Pp4 and mat_mul(Pp4, Pm4) == Z4
    records.append({"gamma": "dirac4", "dim": 4, "trace_Pp": str(sum(Pp4[i][i] for i in range(4)))})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
