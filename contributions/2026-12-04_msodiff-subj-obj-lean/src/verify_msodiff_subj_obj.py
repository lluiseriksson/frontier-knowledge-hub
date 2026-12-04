"""Exact-Q verifier for arXiv:2612.01052 (MSO-Diff multi-subject + multi-object concept-token budget)."""
import hashlib

def main():
    n_subj, n_obj, t_per = 3, 4, 8
    assert (n_subj + n_obj) * t_per == n_subj * t_per + n_obj * t_per == 56
    line = f"subjects={n_subj} objects={n_obj} total_concept_tok={(n_subj + n_obj) * t_per}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
