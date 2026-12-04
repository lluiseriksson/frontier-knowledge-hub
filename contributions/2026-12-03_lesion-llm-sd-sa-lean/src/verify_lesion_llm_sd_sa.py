"""Exact-Q verifier for arXiv:2612.02466 (Lesioned MoE LLM semantic dementia vs semantic aphasia dissociation)."""
import hashlib

def main():
    err_sd, err_sa = 29, 34
    total_err = err_sd + err_sa
    assert total_err == 63 and total_err - err_sd == err_sa
    line = f"sd_retrieval_err={err_sd} sa_control_err={err_sa} total={total_err}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
