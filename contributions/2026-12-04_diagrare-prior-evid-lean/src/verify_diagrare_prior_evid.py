"""Exact-Q verifier for arXiv:2612.01020 (DiagRare-Bench Bayes log-odds posterior: prior + patient evidence)."""
import hashlib

def main():
    lo_prior, lo_evid = -8, 15
    lo_post = lo_prior + lo_evid
    assert lo_post == 7 > 0 > lo_prior
    line = f"rare_prior_lo={lo_prior} patient_evid_lo={lo_evid} posterior_lo={lo_post}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
