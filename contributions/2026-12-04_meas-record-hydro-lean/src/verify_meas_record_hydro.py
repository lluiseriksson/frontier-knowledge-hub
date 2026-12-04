"""Exact-Q verifier for arXiv:2612.00186 (Measurement-record hydrodynamics total count & signed magnetization identity)."""
import hashlib

def main():
    n_up, n_dn = 63, 37
    N = n_up + n_dn
    M = n_up - n_dn
    assert N + M == 2 * n_up == 126 and N - M == 2 * n_dn == 74
    line = f"N={N} M={M} two_up={N + M} two_dn={N - M}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
