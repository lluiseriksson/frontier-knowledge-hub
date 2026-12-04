"""Exact-Q verifier for arXiv:2612.00961 (FedNAP client-nuisance cancellation in pairwise preference margin)."""
import hashlib

def main():
    u_win, u_lose, nuis = 30, 18, 11
    assert (u_win + nuis) - (u_lose + nuis) == u_win - u_lose == 12
    line = f"clean_pref={u_win - u_lose} nuis_invariant={(u_win + nuis) - (u_lose + nuis)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
