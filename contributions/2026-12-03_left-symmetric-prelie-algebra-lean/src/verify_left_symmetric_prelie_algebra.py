"""Exact-Q verifier for 2D non-associative left-symmetric (pre-Lie) algebra & Lie-admissibility Jacobi identity (arXiv:2612.03379)."""
from fractions import Fraction
import hashlib

def prod(x, y):
    # 2D non-associative pre-Lie algebra: e1*e1 = 2*e1, e1*e2 = e2, e2*e1 = 0, e2*e2 = e1
    return (2 * x[0] * y[0] + x[1] * y[1], x[0] * y[1])

def sub(u, v):
    return (u[0] - v[0], u[1] - v[1])

def add(u, v):
    return (u[0] + v[0], u[1] + v[1])

def assoc(x, y, z):
    return sub(prod(prod(x, y), z), prod(x, prod(y, z)))

def comm(x, y):
    return sub(prod(x, y), prod(y, x))

def main():
    lines = []
    ok = True

    e1 = (Fraction(1), Fraction(0))
    e2 = (Fraction(0), Fraction(1))
    basis = [e1, e2]

    # 1. Exhaustive 8-triple basis left-symmetry check (x,y,z) == (y,x,z) and strict non-associativity
    ls_ok = all(assoc(x, y, z) == assoc(y, x, z) for x in basis for y in basis for z in basis)
    nonassoc_witness = assoc(e1, e2, e2)
    na_ok = (nonassoc_witness == (Fraction(-1), Fraction(0)))
    ok &= (ls_ok and na_ok)
    lines.append(f"prelie_2d_basis_8triples: left_sym={ls_ok} assoc(e1,e2,e2)={nonassoc_witness} nonassoc={na_ok}")

    # 2. General rational vectors: left-symmetry & Lie-admissibility (Jacobi identity for [x,y] = x*y - y*x)
    vecs = [
        (Fraction(1, 2), Fraction(-3, 4)),
        (Fraction(2, 3), Fraction(5, 2)),
        (Fraction(-1, 5), Fraction(7, 3)),
    ]
    x, y, z = vecs
    gen_ls = (assoc(x, y, z) == assoc(y, x, z))
    jac = add(add(comm(comm(x, y), z), comm(comm(y, z), x)), comm(comm(z, x), y))
    jac_ok = (jac == (Fraction(0), Fraction(0)))
    ok &= (gen_ls and jac_ok)
    lines.append(f"general_rational: left_sym={gen_ls} commutator_jacobi_zero={jac_ok}")

    # 3. Associated Lie algebra structure constant: [e1, e2] = e1*e2 - e2*e1 = e2 (2D non-abelian solvable Lie algebra aff(1))
    aff_ok = (comm(e1, e2) == e2)
    ok &= aff_ok
    lines.append(f"associated_lie_algebra_aff1: [e1,e2]=e2 ok={aff_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
