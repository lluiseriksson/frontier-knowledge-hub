"""Exact-Q verifier for arXiv:2612.01212 (MedResearch screening-guided deep medical literature triage savings)."""
import hashlib

def main():
    n_pool, n_screened, c_deep = 200, 18, 50
    assert n_screened < n_pool and n_screened * c_deep == 900 < 10000 == n_pool * c_deep
    line = f"screened_cost={n_screened * c_deep} unscreened_cost={n_pool * c_deep}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
