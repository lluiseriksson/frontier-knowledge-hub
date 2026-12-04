"""Exact-Q verifier for arXiv:2612.03921 (Non-Abelian SU(2) Yang-Mills plane-wave algebra)."""
import hashlib

def cross(u, v):
    return (u[1]*v[2] - u[2]*v[1], u[2]*v[0] - u[0]*v[2], u[0]*v[1] - u[1]*v[0])

def add3(a, b, c):
    return (a[0]+b[0]+c[0], a[1]+b[1]+c[1], a[2]+b[2]+c[2])

def main():
    u, v, w = (2, -1, 3), (4, 5, -2), (-3, 2, 7)
    jac = add3(cross(u, cross(v, w)), cross(v, cross(w, u)), cross(w, cross(u, v)))
    assert jac == (0, 0, 0)
    # Non-Abelian commutator [A1, A2] != 0 for non-collinear color vectors
    comm = cross(u, v)
    assert comm != (0, 0, 0)
    assert cross(v, u) == (-comm[0], -comm[1], -comm[2])
    line = f"jacobi={jac} comm_uv={comm}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
